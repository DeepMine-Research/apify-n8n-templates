"""Offline checks for the n8n workflow files, Make blueprints and guides. Standard library only."""
import json
import pathlib
import re
import unittest
from urllib.parse import parse_qs, urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORKFLOWS = sorted((ROOT / "n8n").glob("*.json"))
TEXT_FILES = sorted(
    p for p in ROOT.rglob("*")
    if p.is_file() and ".git" not in p.parts and p.suffix in {".json", ".md", ".py", ".mjs", ".yml"}
)
SECRET_PATTERNS = [
    r"apify_api_[A-Za-z0-9]{10,}",
    r"ghp_[A-Za-z0-9]{20,}",
    r"github_pat_[A-Za-z0-9_]{20,}",
    r"\bsk-[A-Za-z0-9_-]{16,}",
    r"xox[abpr]-[A-Za-z0-9-]+",
    r"hooks\.slack\.com/services/T[A-Z0-9]+",
    r"AKIA[0-9A-Z]{16}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
]
APIFY_RUN_URL = re.compile(r"https://api\.apify\.com/v2/acts/([a-z0-9_-]+)~([a-z0-9-]+)/runs\?")
BLUEPRINTS = sorted((ROOT / "make-blueprints").glob("*.json"))
# The original ten blueprints are named make_<slug>.json and each has a SETUP guide.
LEGACY_BLUEPRINTS = sorted((ROOT / "make-blueprints").glob("make_*.json"))
# The twenty demand workflow blueprints are named make-<slug>.json and carry their setup notes inside.
WORKFLOW_BLUEPRINTS = sorted((ROOT / "make-blueprints").glob("make-*.json"))
APIFY_SYNC_URL = re.compile(
    r"^https://api\.apify\.com/v2/acts/deepmine~([a-z0-9-]+)/run-sync-get-dataset-items\?"
)
# Workflow blueprints call Actors by their permanent 17 character Actor ID.
APIFY_SYNC_ID_URL = re.compile(
    r"^https://api\.apify\.com/v2/acts/([A-Za-z0-9]{17})/run-sync-get-dataset-items\?"
)
# Calls run at 512 MB unless the Actor's own default memory is lower. Pinned exactly.
ACTOR_DEFAULT_MEMORY = {
    "troH5gsbBOwCgUVL3": "256",  # amazon-best-sellers-rank-tracker
    "QQMSqIzLJWP8T4pgr": "256",  # airbnb-reviews-scraper
}


def make_modules(flow):
    """Every module of a Make blueprint flow, including modules inside router routes."""
    for module in flow:
        yield module
        for route in module.get("routes") or []:
            yield from make_modules(route.get("flow") or [])


class WorkflowTests(unittest.TestCase):
    def test_thirteen_workflows(self):
        self.assertEqual(len(WORKFLOWS), 13)

    def test_structure(self):
        for path in WORKFLOWS:
            with self.subTest(workflow=path.name):
                wf = json.loads(path.read_text(encoding="utf-8"))
                self.assertIs(wf.get("active"), False, "must import inactive")
                names = [n["name"] for n in wf["nodes"]]
                self.assertEqual(len(names), len(set(names)), "node names must be unique")
                types = {n["type"] for n in wf["nodes"]}
                self.assertTrue(all(t.startswith("n8n-nodes-base.") for t in types), types)
                self.assertIn("n8n-nodes-base.scheduleTrigger", types)
                self.assertIn("n8n-nodes-base.stickyNote", types)
                for node in wf["nodes"]:
                    self.assertNotIn("credentials", node, f"{node['name']} carries a credential reference")
                for src, outputs in wf["connections"].items():
                    self.assertIn(src, names, f"connection from unknown node {src}")
                    for branch in outputs.get("main", []):
                        for link in branch or []:
                            self.assertIn(link["node"], names, f"connection to unknown node {link['node']}")

    def test_every_apify_run_is_capped(self):
        for path in WORKFLOWS:
            with self.subTest(workflow=path.name):
                wf = json.loads(path.read_text(encoding="utf-8"))
                starts = [
                    n for n in wf["nodes"]
                    if n["type"] == "n8n-nodes-base.httpRequest" and APIFY_RUN_URL.search(n["parameters"].get("url", ""))
                ]
                self.assertEqual(len(starts), 1)
                params = starts[0]["parameters"]
                self.assertEqual(params.get("authentication"), "genericCredentialType")
                self.assertEqual(params.get("genericAuthType"), "httpBearerAuth")
                query = parse_qs(urlparse(params["url"].lstrip("=")).query)
                self.assertEqual(query.get("memory"), ["512"])
                self.assertIn("maxTotalChargeUsd", query)
                settings = next(n for n in wf["nodes"] if n["name"] == "Settings")
                self.assertRegex(settings["parameters"]["jsCode"], r"maxChargeUsd:\s*0\.\d+")

    def test_placeholders_not_real_ids(self):
        for path in WORKFLOWS:
            with self.subTest(workflow=path.name):
                wf = json.loads(path.read_text(encoding="utf-8"))
                for node in wf["nodes"]:
                    if node["type"] in {"n8n-nodes-base.googleSheets", "n8n-nodes-base.slack"}:
                        rl = node["parameters"].get("documentId") or node["parameters"].get("channelId")
                        self.assertTrue(rl["value"].startswith("REPLACE_WITH_"), node["name"])
                    if node["type"] == "n8n-nodes-base.airtable":
                        for key in ("base", "table"):
                            self.assertTrue(node["parameters"][key]["value"].startswith("REPLACE_WITH_"), node["name"])
                    if node["type"] == "n8n-nodes-base.httpRequest" and "api.apify.com" not in node["parameters"]["url"]:
                        self.assertTrue(node["parameters"]["url"].startswith("REPLACE_WITH_"), node["name"])
                        self.assertIs(node.get("disabled"), True, f"{node['name']} must ship disabled")

    def test_overview_note_layout(self):
        for path in WORKFLOWS:
            with self.subTest(workflow=path.name):
                wf = json.loads(path.read_text(encoding="utf-8"))
                notes = [n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.stickyNote"]
                overview = [n for n in notes if n["parameters"].get("color") == 1]
                self.assertEqual(len(overview), 1, "one yellow overview note")
                text = overview[0]["parameters"]["content"]
                self.assertIn("### How it works", text)
                self.assertIn("### Setup", text)
                self.assertLessEqual(len(text.split()), 300)
                self.assertGreaterEqual(len(text.split()), 100)
                for note in notes:
                    if note is not overview[0]:
                        self.assertEqual(note["parameters"].get("color"), 7)
                        self.assertLess(len(note["parameters"]["content"].split()), 50)


class MakeBlueprintTests(unittest.TestCase):
    def test_thirty_blueprints(self):
        self.assertEqual(len(LEGACY_BLUEPRINTS), 10)
        self.assertEqual(len(WORKFLOW_BLUEPRINTS), 20)
        self.assertEqual(len(BLUEPRINTS), 30)

    def test_ten_blueprints_with_guides(self):
        for path in LEGACY_BLUEPRINTS:
            guide = path.with_name("SETUP_" + path.stem.removeprefix("make_") + ".md")
            with self.subTest(blueprint=path.name):
                self.assertTrue(guide.exists(), guide.name)
                self.assertIn(path.name, guide.read_text(encoding="utf-8"))

    def test_structure(self):
        for path in BLUEPRINTS:
            with self.subTest(blueprint=path.name):
                text = path.read_text(encoding="utf-8")
                bp = json.loads(text)
                self.assertTrue(bp.get("name"))
                self.assertIn("metadata", bp)
                modules = list(make_modules(bp["flow"]))
                ids = [m["id"] for m in modules]
                self.assertEqual(len(ids), len(set(ids)), "module ids must be unique")
                for module in modules:
                    self.assertRegex(module["module"], r"^[a-z0-9-]+:[A-Za-z]+$")
                    self.assertIsInstance(module.get("version"), int)
                    self.assertIsNone((module.get("parameters") or {}).get("__IMTCONN__"), "stored connection")
                for ref in set(re.findall(r"\{\{(\d+)\.", text)):
                    self.assertIn(int(ref), ids, f"reference to unknown module {ref}")

    def test_every_apify_call_is_capped(self):
        for path in BLUEPRINTS:
            with self.subTest(blueprint=path.name):
                bp = json.loads(path.read_text(encoding="utf-8"))
                calls = [
                    m for m in make_modules(bp["flow"])
                    if m["module"] == "http:ActionSendData" and "api.apify.com" in m["mapper"]["url"]
                ]
                self.assertGreaterEqual(len(calls), 1)
                for module in calls:
                    url = module["mapper"]["url"]
                    if path in LEGACY_BLUEPRINTS:
                        self.assertRegex(url, APIFY_SYNC_URL)
                        memory = "512"
                    else:
                        self.assertRegex(url, APIFY_SYNC_ID_URL)
                        memory = ACTOR_DEFAULT_MEMORY.get(APIFY_SYNC_ID_URL.match(url).group(1), "512")
                    query = parse_qs(urlparse(url).query)
                    self.assertEqual(query.get("memory"), [memory])
                    self.assertIn("maxTotalChargeUsd", query)
                    headers = {h["name"]: h["value"] for h in module["mapper"]["headers"]}
                    self.assertEqual(headers.get("Authorization"), "Bearer REPLACE_WITH_YOUR_APIFY_API_TOKEN")

    def test_placeholders_not_real_ids(self):
        for path in BLUEPRINTS:
            bp = json.loads(path.read_text(encoding="utf-8"))
            for module in make_modules(bp["flow"]):
                mapper = module.get("mapper") or {}
                for key in ("spreadsheetId", "channel", "base", "table"):
                    if key in mapper:
                        with self.subTest(blueprint=path.name, module=module["id"], field=key):
                            self.assertTrue(str(mapper[key]).startswith("REPLACE_WITH_"))


class RepositoryTextTests(unittest.TestCase):
    def test_no_secrets(self):
        for path in TEXT_FILES:
            text = path.read_text(encoding="utf-8")
            for pattern in SECRET_PATTERNS:
                with self.subTest(file=str(path.relative_to(ROOT)), pattern=pattern):
                    self.assertIsNone(re.search(pattern, text))

    def test_no_dashes_or_local_paths(self):
        for path in TEXT_FILES:
            text = path.read_text(encoding="utf-8")
            with self.subTest(file=str(path.relative_to(ROOT))):
                self.assertNotIn("\u2014", text)
                self.assertNotIn("\u2013", text)
                # Built from parts so this file does not match its own pattern.
                local = "|".join(["/" + "home/", "/" + "Users/", "C:" + r"\\\\" + "Users"])
                self.assertIsNone(re.search(local, text))

    def test_local_links_exist(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for target in re.findall(r"\]\(([^)#\s]+)\)", path.read_text(encoding="utf-8")):
                if re.match(r"[a-z]+:", target):
                    continue
                with self.subTest(file=str(path.relative_to(ROOT)), link=target):
                    self.assertTrue((path.parent / target).exists())


if __name__ == "__main__":
    unittest.main()
