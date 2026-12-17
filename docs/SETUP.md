# Setup and reproducibility

Use Python 3.12, run from the repository root and keep `.env` and generated document data private. The original launchers and dependency files have not been changed. The runtime requirements are mostly unpinned, so installations at different dates may differ.

## Windows: CPU-first troubleshooting

Follow the README's CPU setup in a new virtual environment. If your existing GPU environment is broken, create a separate venv in a separate project copy rather than overwriting a known working environment. CPU inference may be slow. Use `DEVICE=cpu` explicitly in `.env` and confirm the device with `/health`. For a basic PyTorch smoke check:

```powershell
.\.venv\Scripts\python.exe -c "import torch; print(torch.__version__, torch.cuda.is_available()); print(torch.ones(2)+1)"
```

## GPU path

The original instructions reference CUDA 12.6 wheels. Do not assume they support an RTX 5060 or your installed driver. Select a PyTorch wheel that explicitly supports your GPU architecture and compatible NVIDIA driver from the [official PyTorch installation selector](https://pytorch.org/get-started/locally/). Test a real tensor operation, not only `cuda.is_available()`:

```powershell
.\.venv\Scripts\python.exe -c "import torch; print(torch.__version__,torch.version.cuda); print(torch.cuda.get_device_name(0)); print(torch.cuda.get_device_capability(0)); print(torch.ones(2,device='cuda')+1)"
```

If that fails, use CPU or resolve the driver/wheel mismatch first. The project has not been validated on the user's RTX 5060 in this update.

## Linux / macOS (CPU, from root)

```bash
python3.12 -m venv .venv
source .venv/bin/activate
# Linux CPU: use official CPU wheel index. On macOS use the official platform-specific install command instead.
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements/phase4-api.txt -r requirements/phase14-hinglish.txt rapidfuzz
cp .env.example .env
```

On macOS install `torch torchvision` using the official selector rather than the Linux CPU index if necessary. Set `DEVICE=cpu` and configure the Groq key/model locally. The original phase14 package pins may not have wheels for every platform; Windows and Linux/macOS full installation are not verified by this upgrade.

```bash
python -m backend.app.nlp.romanized_hindi
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

Models download on initial use/startup (OCR, E5, BGE, IndicLID and IndicXlit). Allow sufficient disk and memory. `PRELOAD_MODELS=false` can help diagnose basic startup, but it does not eliminate model requirements when uploading or asking a question. `QUERY_LID=lexicon` is an existing fallback setting, not equivalent to the full Hinglish model.

## Verify service and dependencies

```bash
python -m pip check
python -m pip freeze
```

Open `/health`, `/docs` and `/workspace.html` at `http://127.0.0.1:8000`. `groq_configured` only indicates a configured key, not successful authentication. Run an actual answer request with the sample before claiming end-to-end success. Do not share keys or private document text in logs.

## Reproducibility notes

- `requirements/portfolio-ci.txt` pins direct dependencies of the offline checks only; it is not a lockfile for GPU inference.
- The original requirements may rely on transitive RapidFuzz; the setup explicitly installs it because the verifier imports it.
- After a known-good complete installation, record `pip freeze`, Python, OS, CUDA/driver and model revisions separately. Do not commit credentials or cached personal data.
- Historical document generation uses Windows `C:/Windows/Fonts/Nirmala.ttc`. Linux font replacement changes render geometry and therefore may change the evaluation. No font path or experiment was modified. Use the original Windows evaluation setup for faithful reproduction, and keep existing artifacts intact.
- Do not run evaluation scripts that overwrite recorded results unless making a separate, documented experiment.

## Dependency security

The December 2026 local dependency maintenance updated Filelock to 4.3.0 and Setuptools to 84.1.0. Dependency consistency and runtime import checks passed. The subsequent pip-audit scan reported no known vulnerabilities in the successfully audited packages.

CUDA-specific PyTorch and Torchvision builds could not be audited through PyPI. Full model-enabled inference validation remains separate from the offline CI checks. These locally tested versions do not constitute a complete runtime lockfile.
