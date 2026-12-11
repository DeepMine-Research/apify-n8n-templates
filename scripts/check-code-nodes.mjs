// Compiles every n8n Code node without running it. Exits 1 on the first syntax error.
import { readdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const dir = join(dirname(fileURLToPath(import.meta.url)), '..', 'n8n');
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
let checked = 0;
let failed = 0;
for (const file of readdirSync(dir).filter((f) => f.endsWith('.json')).sort()) {
  const workflow = JSON.parse(readFileSync(join(dir, file), 'utf8'));
  for (const node of workflow.nodes) {
    if (node.type !== 'n8n-nodes-base.code') continue;
    try {
      // n8n runs Code node bodies inside an async function with $input, $ and helpers in scope.
      new AsyncFunction('$input', '$', '$getWorkflowStaticData', node.parameters.jsCode);
      checked += 1;
    } catch (err) {
      failed += 1;
      console.error(`${file}: ${node.name}: ${err.message}`);
    }
  }
}
console.log(`${checked} Code nodes compiled, ${failed} failed`);
process.exit(failed ? 1 : 0);
