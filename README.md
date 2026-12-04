# EvidenceTrace
**Semantic drift and uncertainty loss in multi-stage LLM summarization**  
M Charan Sai Teja · Group 1 — Large Language Models

EvidenceTrace is a local research workbench for comparing two summarization pipelines using the same model and word target. The conventional pipeline receives only its prior text; the grounded pipeline additionally receives the original source. This is a source-grounding experiment, not a vector-search RAG benchmark.

## Start on Windows
1. Clone the repository or extract the ZIP. Open the folder containing `app.py`.
2. Double-click `START.bat`. Python 3.10 or newer is required. A browser opens automatically. The terminal displays the local URL; the default is `http://127.0.0.1:5057/` and the launcher uses the next free port if necessary. Keep the terminal open.
3. Run the **Offline demo** to check the interface. It is a deterministic truncation fixture, **not an LLM and not research evidence**.
4. Double-click `CONFIGURE_KEYS.bat` to create and open `.env`. Paste your provider keys after the equals signs, save and close. Choose Gemini or Groq in the webpage, click **Load available models**, and select a text-generation model. The backend reads `.env` for each live request; existing environment variables take precedence. Keys are never sent to the browser or included in exports. Keep `.env` private.
5. Choose one passage and run a five-stage paired experiment. Review the outputs, then export JSON, CSV and the practical article draft. See the [testing and submission guide](docs/TESTING_AND_PUBLICATION.md).

On macOS/Linux: `python3 app.py`. In VS Code terminal: `python app.py` or `py -3 app.py`. Override the port with `python app.py --port 5057`. No Flask, Node, database service or package installation is required for pasted text. For optional PDF text extraction install `python -m pip install -r requirements.txt` (Windows: `INSTALL_PDF.bat`), then restart. Scanned PDFs need separate OCR. Extraction covers the first 50 pages / 60,000 characters; use short excerpts for controlled experiments.

## Project structure
- `app.py`: local HTTP backend, Gemini and Groq REST adapters, prompts and regex scoring.
- `static/`: custom interface, live request orchestration, plots, manual judgments, exports.
- `data/dataset.json`: 20 fictional passages across five domains, each with annotated attributes for the evaluator. These are synthetic, not claims about real studies.
- `docs/`: theoretical article, conceptual architecture, testing/submission guide and practical article manuscript.
- `tests/`: standard-library automated tests.
- `results/` holds your local exports. The two recorded live runs are in [evidence/](evidence/README.md).

## Research method
Use the same source passage, model ID, target words, stage count and provider settings for each pair. Stage 1 receives the original as current text in both methods; the grounded prompt also includes the source as authoritative reference. Later stages use the preceding output of their own chain. Alternating order by replicate reduces simple order effects but does not fully control provider load or model updates. A word target is a prompt constraint, not a guarantee. Record actual word counts. Do not compare results across different models or settings as if paired.

The regex evaluator checks annotated required attributes with case-insensitive patterns. It is a screening proxy: it can fail on paraphrases, negation and numerical context. Manual judgments override proxies for each attribute. **Review all attributes for any results reported as semantic accuracy.** Retention = retained / annotated attributes × 100. The dashboard averages per-output scores across completed pairs at a given stage, not across unmatched outputs. Category-specific scores exclude outputs with no annotations of that category. A missing annotation produces no score, not zero. A distorted attribute is not automatically a hallucination or claim inflation; report those qualitatively unless separately annotated. Latency is backend wall-clock time for the request and parsing; offline demo latency has no inference meaning. Token counts are provider-reported or blank. Compression is relative to original source word count. Source access may increase token cost; do not assume improvement.

## Data and confidentiality
The local server binds to loopback. Live requests transmit source text to your chosen API provider; do not upload private documents without authorization. Runs save in browser local storage for the current URL/port. Export JSON frequently; import allows reopening/resuming on another port. A live run must use the same provider and model when resumed; ensure the provider key is configured locally. API errors stop the sequence and retain completed outputs. Provider quotas, billing and model support are outside this project's control. Confirm before submitting a batch. One passage × five stages × two methods = 10 requests per replicate. Five passages = 50; all 20 = 200. Run more only if quota permits. A timed-out request may have been processed and billed.

## Verification
`python -m unittest discover -s tests -v` runs offline tests; no API keys needed. The offline demo is not measured live evidence. Two separate live experiments are included under `evidence/`. The `.gitignore` excludes JSON, CSV and Markdown exports in `results/`. Screenshots are tracked if you add them, so check their contents before sharing.

## API documentation
- Google Gemini API: https://ai.google.dev/api/generate-content and https://ai.google.dev/api/models
- Groq API: https://console.groq.com/docs/api-reference and https://console.groq.com/docs/models

## Live experiment evidence

See [the experiment record](evidence/README.md) for both live runs, raw JSON and CSV exports, screenshots, and limitations. These are exploratory observations from one synthetic passage; automatic retention scores are not semantic accuracy. The practical manuscript in `docs/` is a draft, not a published article.
