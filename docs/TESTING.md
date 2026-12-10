# Testing matrix

This update preserves the original application and test files. The new offline CI is deliberately narrower than the full suite and requires no GPU, model downloads or Groq key. A green badge means the offline scope passed, not that the complete pipeline ran.

## Offline CI / local smoke checks

From the repository root, using Python 3.12 and Node.js 22:

```bash
python -m pip install -r requirements/portfolio-ci.txt
python .github/scripts/run_offline_checks.py
```

Prefer a separate virtual environment for the scoped dependencies. The runner explicitly selects existing deterministic verification, dataset and stored-report tests, plus five new model-free checks (syntax, sample rendering, quality primitives, local frontend references, portfolio assets and links). It uses `--noconftest` because the original global fixtures import the Groq SDK. No original tests are removed, disabled or changed. In particular, the Phase 11 font-dependent test and two Phase 18 script-aware scoring tests are outside this scope; these require the original Windows font or transliteration dependencies. Many additional original integration tests require models and/or GPU.

## Full application validation (friend's machine)

Use [setup instructions](SETUP.md). Test from the root with a functioning Python 3.12 environment, model downloads complete and a compatible GPU for GPU-specific assertions. Set `DEVICE=cpu` for basic CPU application smoke testing; the full suite contains tests explicitly asserting GPU usage, so CPU mode is not equivalent to a full GPU test.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
```

Do not report tests that skip or fail as passed. Some historical exact-match assertions may depend on private originals or the original scoring environment. Record complete summary, not only the pass count. Keep credentials out of shared logs.

Start the server using the README. Check `/health` reports the intended device and loaded models, then test the workspace on the bundled synthetic notice:

1. Open landing and workspace; check browser console and responsive layout.
2. Upload the sample PNG and the bundled sample PDF (`backend/tests/samples/notice_en_hi.pdf`); confirm pages and layout render.
3. Ask `What is the late fee?` (500), `परीक्षा शुल्क कितना है?` (1200), and `pariksha shulk kitna hai` (1200). Verify amounts against the document and confirm the highlighted source matches.
4. Ask `hostel curfew timing`; verify no unrelated answer or source is presented.
5. Verify passage selection, zoom, reload, recent-document removal, validation of unsupported uploads, and handling of network/API failure. Do not use private documents.
6. For the original browser integration suite, install Playwright as documented by the original project, start the server and run:

```powershell
.\.venv\Scripts\python.exe -m pip install playwright
.\.venv\Scripts\python.exe backend/tests/e2e_browser.py
```

7. Capture actual screenshots and a short recording of the sample workflow, with no API key, private document or private browser data visible. Report results and any failures before replacing the schematic in the README.

## Environment limits of this portfolio update

Full dependency installation, live inference and API startup could not be verified in the isolated Linux/Python 3.13 environment. The full original test collection was blocked by unavailable packages. Chromium navigation was blocked by the environment; no browser screenshot or end-to-end browser pass is claimed. The recorded evaluation data are not freshly reproduced. The scoped offline CI has been successfully validated through GitHub Actions.
