# Acceptance criteria mode (`ac [url]`)

Load this for `ac`. Goal: one pass/fail line per acceptance criterion (AC), each with evidence, run against a local server with fake data.

## Steps

1. Find the ACs: the text the owner gave, else `SPEC.md` / `PLAN.md` / the work card's KEY FACTS, else `TEST_PLAN.md`. Number them (AC-1, AC-2...). If an AC is vague ("works well"), restate it as something observable and show the owner the restatement before running; unclear ones stay `evidence-gap`.
2. Classify each AC: **browser-observable** (a click, a field, a visible result, a status, a stored value), **server-only** (needs a test runner, not a browser: mark `not browser-testable`, point to dev-studio), or **judgment** (feel, taste, wording quality: mark `needs the owner`).
3. Write one small script per flow, not one per AC; several ACs can share a flow. Use roles, labels and visible text for locators, the way a user finds things. Use the snippet below.
4. Run with the fixture rules: console errors, page errors, 4xx and off-origin requests fail the AC they happen in. Fresh browser context per flow; `retries 0` (a retry hides flakiness; fix the test).
5. Report as a table: `AC | Result | Evidence`. Evidence is a screenshot path, a text value read from the page, or the request that was observed. A PASS with no evidence is not a PASS.
6. For every role the app has, run the flow once as each, including one that is denied. A denied-role AC passes only when the page shows the denial and the data is absent from the response, not merely hidden.
7. Cover the unhappy paths each AC implies: empty, invalid input, server error (use `route` to return 500), slow response.

## Snippet (ESM, plain Playwright; save as `.studio/qa/ac.mjs` and run `node .studio/qa/ac.mjs`)

```js
import { chromium } from 'playwright';
const BASE = process.argv[2] ?? 'http://127.0.0.1:3000';
const results = [];
const bad = [];
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 375, height: 812 } });
const page = await ctx.newPage();
page.on('console', m => ['error', 'warning'].includes(m.type()) && bad.push('console: ' + m.text()));
page.on('pageerror', e => bad.push('pageerror: ' + e.message));
page.on('response', r => r.status() >= 400 && bad.push(`${r.status()} ${r.url()}`));

async function ac(id, text, fn) {
  bad.length = 0;
  try { const evidence = await fn(); results.push([id, bad.length ? 'FAIL' : 'PASS', text, bad.length ? bad[0] : evidence]); }
  catch (e) { results.push([id, 'FAIL', text, String(e.message).split('\n')[0]]); }
}

await page.goto(BASE);
await ac('AC-1', 'Visitor sees the page heading', async () => (await page.getByRole('heading', { level: 1 }).innerText()));
// await ac('AC-2', 'Submitting an empty form shows an error', async () => { await page.getByRole('button', { name: 'Send' }).click(); return await page.getByRole('alert').innerText(); });

for (const r of results) console.log(r.join(' | '));
await browser.close();
process.exit(results.some(r => r[1] === 'FAIL') ? 1 : 0);
```

Adapt AC lines; keep the shape. When an AC needs a signed-in user, create the state once with a throwaway account and reuse it (`ctx.storageState`), kept out of git.

## Output

Write `.studio/qa/ac-report.md`: the table, then a `Not browser-testable` list and a `Needs the owner` list, then the RESULT line. Dev-studio's Gate 6 reads this table as "every AC confirmed by the QA runner".
