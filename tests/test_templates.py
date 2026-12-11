"""Offline checks for the n8n workflow files and guides. Standard library only."""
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


class WorkflowTests(unittest.TestCase):
    def test_five_workflows(self):
        self.assertEqual(len(WORKFLOWS), 5)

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
