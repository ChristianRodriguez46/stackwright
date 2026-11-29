# Helper scripts

Optional scripts the stackwright skills can run: contrast and color checks, design-tell and motion scanners, a component checker, browser QA and screenshot comparison, reference measuring, and the delivery check. They are kept outside the plugin folder, so installing the plugin does not install them.

## Using them

1. Clone this repository.
2. When a skill asks for a script (for example `scripts/contrast-check.py` in visual-design), it runs `tools/<skill>/scripts/<script>` from your clone. Tell Claude where the clone is if it is not in the workspace.
3. Without them, each skill uses a lighter manual method and says which one ran.

| Folder | Scripts | Needs |
|---|---|---|
| `dev-studio/scripts/` | `studio.py`: delivery check, delivery zip, changed-files zip | Python 3.8+, git |
| `visual-design/scripts/` | `contrast-check.py`, `tells-scan.py`, `wiring-inventory.py` | Python 3.8+ |
| `motion-design/scripts/` | `motion-scan.py` | Python 3.8+ |
| `ui-build/scripts/` | `component-check.py` | Python 3.8+ |
| `reference-study/scripts/` | `colors.py`, `sample_palette.py`, `measure.mjs`, `recording.mjs`, `palette.mjs` | Python 3.8+ (Pillow for the sampler); Node with Playwright; ffmpeg |
| `browser-qa/scripts/` | `qa-pass.mjs`, `compare.mjs` | Node 18+ with Playwright and a Chromium-based browser |

Each script explains its options with `--help`. What each one reads, writes and runs is listed in [SECURITY.md](../SECURITY.md).

## Self-tests

From the repository root:

```
python3 -I tools/dev-studio/scripts/test/run_tests.py
python3 -I tools/visual-design/scripts/test/run_tests.py
python3 -I tools/motion-design/scripts/test/run_tests.py
python3 -I tools/ui-build/scripts/test/run_tests.py
node tools/browser-qa/scripts/self-test.mjs
```
