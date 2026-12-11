<div align="center">

# Drishti

<img src="docs/assets/header.svg" alt="Drishti — multilingual visual document intelligence" width="100%" />

**Evidence-grounded question answering for Hindi, English and Hinglish visual documents.**

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-ML-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![EasyOCR](https://img.shields.io/badge/EasyOCR-Vision-8B78C6?style=flat-square)](https://github.com/JaidedAI/EasyOCR)
[![FAISS](https://img.shields.io/badge/FAISS-Search-44798B?style=flat-square)](https://github.com/facebookresearch/faiss)
[![RAG](https://img.shields.io/badge/RAG-Hybrid-D9BB83?style=flat-square)](#architecture)
[![Groq](https://img.shields.io/badge/Groq-LLM-F55036?style=flat-square)](https://groq.com/)
[![Offline CI](https://github.com/ritikyadav9818/Drishti/actions/workflows/ci.yml/badge.svg)](https://github.com/ritikyadav9818/Drishti/actions/workflows/ci.yml)

[Overview](#overview) · [Demo](#demo) · [Architecture](#architecture) · [Results](#results) · [Getting started](#getting-started)

</div>

## Overview

Drishti combines computer vision, multilingual NLP and retrieval-augmented generation (RAG) to answer questions about scanned notices, images and PDFs. It extracts text and layout, retrieves relevant passages, and generates an answer accompanied by a source region. The application can refuse unsupported questions, or distinguish a service outage from a genuine refusal.

> **Research prototype.** Evidence checks reduce some unsupported answers; they do not guarantee that an answer is true or that its source is semantically sufficient. The recorded experiments are primarily synthetic, with a smaller real-photo evaluation.

| Clean answerable questions | Clean unanswerable questions | Languages | Median latency |
| :---: | :---: | :---: | :---: |
| **128/129** correct | **42/42** refused | **3** | **1.56 s** |
| Phase 18 recorded eval | Same clean set | Hindi, English, Hinglish | 30 colloquial questions, recorded run |

## Demo

![Animated schematic of the document intelligence pipeline](docs/assets/pipeline-walkthrough.gif)

*Animated schematic using the actual bundled synthetic notice; not a screen recording or live inference.* A verified application screenshot gallery is pending a complete model-enabled run.

| Bundled example | Interactive workspace |
| --- | --- |
| [![Synthetic bilingual notice](frontend/assets/sample_notice.png)](frontend/assets/sample_notice.png) | Upload an image/PDF or use the bundled sample. Ask a question, examine the highlighted region and retrieved passages. |

Try the included notice with these questions after starting the server:

- English: `What is the late fee?`
- Hindi: `परीक्षा शुल्क कितना है?`
- Hinglish: `pariksha shulk kitna hai`
- Unsupported question: `hostel curfew timing`

The actual results depend on OCR, loaded models and the configured LLM service. The existing landing page is illustrative; its historical charts are not a live benchmark.

## Features

| Module | Capabilities |
| --- | --- |
| Document processing | PDF/image rendering, OCR, layout regions, table-cell recovery and numeric reconciliation |
| Multilingual NLP | Text normalization, language detection, entities, Roman-script Hindi handling |
| Retrieval | BM25 sparse search, multilingual E5 dense search, FAISS and weighted reciprocal rank fusion |
| Reranking | BGE multilingual cross-encoder |
| Answering | Groq structured JSON responses, optional query translation, passage identifiers and evidence quotes |
| Verification | Deterministic quote and numeric grounding, relevance checks, span-level OCR quality and refusal |
| Workspace | Source highlighting, passage inspection, zoom, page navigation and recent documents |
| Evaluation | Recorded baselines, ablations, multilingual questions, calibration and real-photo diagnostics |

## Architecture

![Drishti architecture: document indexing and question answering](docs/assets/architecture.svg)

The upload pipeline renders each page, extracts OCR boxes and layout, normalizes text, builds chunks with page coordinates, and stores the BM25 and dense indexes. During question answering, the system normalizes the query, optionally translates it, combines sparse and dense rankings using RRF, and reranks the retrieved passages. The default verified gate asks the LLM for structured output and checks the evidence before returning a cited answer, refusal or service fallback.

The original threshold gate remains available for comparative evaluation. The pretrained reranker is the shipped model; the historical fine-tuning experiments did not justify replacing it.

## Technology stack

| Layer | Tools |
| --- | --- |
| Backend | Python 3.12, FastAPI, Uvicorn, Pydantic |
| Vision | EasyOCR, PyMuPDF, OpenCV, Pillow |
| NLP | langdetect, indic-transliteration, IndicLID, IndicXlit, wordfreq |
| Retrieval | rank_bm25, Sentence Transformers, multilingual-E5-small, FAISS, RRF |
| Reranking | BAAI/bge-reranker-v2-m3 |
| Generation | Groq API, configurable gpt-oss models |
| Frontend | HTML, CSS, JavaScript; same-origin API |
| Validation | pytest, existing browser tests, offline GitHub Actions |

## Results

All figures are **historical recorded experiments**, not a fresh benchmark or a guarantee of production performance. The latest committed [Phase 18 report](eval/results/phase18/report.json) and [evaluation summary](eval/results/SUMMARY.md) contain the protocol, scoring rules and caveats.

![Recorded evaluation: threshold baseline versus Phase 18](docs/assets/evaluation.svg)

| Clean evaluation (171 questions) | Threshold gate | Phase 18 verified gate |
| --- | ---: | ---: |
| Correct answerable questions | 120/129 | 128/129 |
| Unanswerable questions refused | 42/42 | 42/42 |
| Refusal F1 | 0.903 | 0.988 |
| Unsupported-answer rate (as scored) | 1/120 (0.83%) | 2/128 (1.56%) |

| Colloquial evaluation (53 questions) | Threshold gate | Phase 18 verified gate |
| --- | ---: | ---: |
| Correct answerable questions | 27/35 | 33/35 |
| Correct Hinglish answers | 5/12 | 11/12 |
| Unanswerable questions refused | 18/18 | 18/18 |

The clean-set unsupported-answer rate increased compared with the threshold baseline, despite improved coverage. On three real-document/photograph sets, Phase 18 recorded 45 correct answerable answers, four wrong answerable answers, 39 answerable refusals and three answers to unanswerable questions (27/30 correctly refused). The measured median latency of 1,556 ms (p95 1,968 ms) is from 30 colloquial questions on the original setup, not a CPU benchmark. See [results notes](docs/RESULTS.md) for further context.

## Project structure

```text
Drishti/
├── .github/workflows/        # Offline CI checks
├── backend/
│   ├── app/
│   │   ├── api/              # Upload, ask and health endpoints
│   │   ├── cv/               # Rendering, OCR, layout and cells
│   │   ├── llm/              # Groq, prompts and verification
│   │   ├── nlp/              # Cleaning, language and entities
│   │   ├── rag/              # Chunks, indexes, retrieval and reranking
│   │   ├── store/            # Local document persistence
│   │   ├── answer_gate.py
│   │   └── main.py
│   └── tests/                # Original unit and integration tests
├── design_reference/         # Original visual design references
├── eval/                     # Evaluation code, data and recorded results
├── frontend/                 # Landing page and workspace
│   ├── assets/
│   ├── css/
│   └── js/
├── requirements/             # Runtime dependencies and offline CI pins
├── docs/                     # Setup, testing, results and visual assets
├── .env.example
├── .gitattributes
├── .gitignore
├── pytest.ini
├── start_all.bat
├── stop_all.bat
└── README.md
```

## Getting started

**Prerequisites:** Python 3.12, Git, internet for initial model downloads and Groq calls, and a Groq API key for live generation. A compatible CUDA setup is recommended; CPU mode is supported by the application's configuration but may be considerably slower. See [setup and GPU troubleshooting](docs/SETUP.md) before choosing a PyTorch build.

### Windows (PowerShell, CPU path)

```powershell
git clone https://github.com/ritikyadav9818/Drishti.git
cd Drishti
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements/phase4-api.txt -r requirements/phase14-hinglish.txt rapidfuzz
Copy-Item .env.example .env
```

Edit `.env` locally: set `DEVICE=cpu`, `GROQ_API_KEY` and a model supported by your account. Do not commit the key.

```powershell
.\.venv\Scripts\python.exe -m backend.app.nlp.romanized_hindi
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

Open [http://localhost:8000](http://localhost:8000) after startup completes. Windows launchers `start_all.bat` and `stop_all.bat` are unchanged; the manual launch above is useful for CPU troubleshooting. For macOS/Linux and GPU setup, see [SETUP.md](docs/SETUP.md). The original application defaults to CUDA, with fallback when CUDA is unavailable; choosing CPU explicitly avoids relying on an unsupported GPU kernel.

## Testing and reproducibility

The [offline CI workflow](.github/workflows/ci.yml) has successfully validated 66 deterministic tests, rendering checks and static frontend checks without secrets, GPUs or model downloads. It does **not** exercise live model inference or end-to-end API behavior. The full original pytest suite includes tests with model and Windows-font prerequisites. See the [testing matrix](docs/TESTING.md) for commands, exclusions and the complete validation procedure.

## Privacy and limitations

- Do not upload confidential material to a public instance: extracted document passages may be transmitted to the configured Groq service. The application is designed for local use and has no production authentication layer.
- Public evaluation records contain redacted personal identifiers. Some contextual document information remains, and the original real photographs are not distributed. Historical metrics are retained, but redacted labels may prevent exact-match reproduction against the private originals.
- OCR noise, poor photos, ambiguous queries, domain shifts and misleading but genuine quotes can cause errors or refusals.
- Model downloads, provider availability and dependency versions affect reproducibility. The offline CI pins cover only the deterministic subset, not the complete runtime.
- A static portfolio preview would show the illustrative landing page only, not a working inference service. See [preview proposal](docs/OFFLINE_PREVIEW.md).

**Future work:** broader evaluation on consented documents, improved OCR on difficult photographs, portable evaluation font handling, pinned runtime environments, stronger semantic grounding and a verified live demo.

## Documentation

| Guide | Contents |
| --- | --- |
| [Setup](docs/SETUP.md) | CPU/CUDA, model downloads, Windows and Linux |
| [Testing](docs/TESTING.md) | Offline checks and complete validation procedure |
| [Results](docs/RESULTS.md) | Interpretation of recorded metrics |
| [Evaluation summary](eval/results/SUMMARY.md) | Historical experiments and limitations |
| [Static preview](docs/OFFLINE_PREVIEW.md) | Hosting scope and privacy |
| [Original design notes](design_reference/DESIGN_REFERENCE_README.md) | Frontend design provenance |

## Author

**Ritik Yadav** — B.Tech project exploring multilingual document intelligence, computer vision and evidence-grounded retrieval-augmented generation.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Acknowledgements

Built using open-source libraries and pretrained models from their respective authors. Groq provides the configured generation service.
