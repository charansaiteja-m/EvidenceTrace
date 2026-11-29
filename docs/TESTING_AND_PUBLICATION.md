# EvidenceTrace | Testing and submission checklist

## Run everything in one session
1. Double-click `START.bat` after extraction. Open the displayed URL if the browser doesn't open. No packages needed for text.
2. Keep Offline demo selected; choose ET-01 and five stages. Run paired experiment. Confirm ten outputs, bar chart, inspection and CSV/JSON exports. Do **not** use this run in the article as evidence.
3. Configure the key in `.env` using `CONFIGURE_KEYS.bat`, switch to Gemini, load models and choose a fast text generation model. Start with ET-01, 35 words, five stages, one replicate, provider-default temperature (or a supported fixed temperature). Confirm live request count. If 429 occurs, preserve partial output and resume only after quota permits.
4. Inspect each of the ten outputs against the original, including the tentative wording, sample size, upper bound, supervised conditions, and lack of evidence for independent learning. For each attribute, select retained, missing or distorted. Retained means the intended meaning is correct, even if rephrased. Missing means not expressed. Distorted means contradicted or strengthened beyond the source. Mark every attribute manually for results used in the article.
5. Export JSON, CSV and the generated practical article draft. Rename the files with a provider/model identifier, and place in `results/`. Keep actual model IDs and configuration. Take screenshots of source input, completed run overview, early and late paired summaries, and manual review (never show API keys). Add screenshots to `results/` only after checking them for personal data.
6. Repeat with scope First five passages if quota allows; that uses 50 live generation requests. To measure within-model variability set replicates to 2 (100 requests). Each run is separate; export first. Optionally run the same configuration on Groq and save separately. Compare models descriptively; settings/tokenization differ by provider. A small pilot is valid if labeled clearly; no fabricated data or overstated conclusions.
7. Use `Export results & article draft` after manual review. This creates Markdown containing the actual paired stage means, sample size, model, settings and example outputs. Use that file to fill the results and interpretation in `PRACTICAL_ARTICLE.md`. Do not publish unfinished placeholders or simulated scores.

## What to submit
- Published theoretical Medium article link (Group 1: LLMs).
- Published practical Medium article link, as recommended in the assignment brief.
- Public GitHub repository link containing code, README, synthetic dataset, testing procedure and reviewed evidence you choose to share.
- Keep screenshots and actual exported results as implementation evidence in the practical article. Use the conceptual diagram in `docs/Conceptual_Architecture.png` if relevant; it depicts the larger proposed retrieval/validation design, not a claim that vector retrieval or automated semantic validation is implemented here.

## GitHub
Create an empty public repository named `EvidenceTrace`, without pre-populated README. In the extracted project folder run:
```
git init
git add .
git commit -m "Implement EvidenceTrace paired summarization research workbench"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/EvidenceTrace.git
git push -u origin main
```
Replace YOUR_USERNAME; if already a repository, use its existing remote. The live server is local; GitHub Pages cannot run a Python backend. Do not add credentials. The results ignore rules exclude CSV/JSON/Markdown; only force-add individually reviewed synthetic-source evidence if you intend it to be public. Use actual screenshot captions, not mock screenshots. Check the public repository and Medium links in an incognito window.

## Troubleshooting
- Python not found: install Python 3.10+ from python.org with PATH enabled; reopen the terminal.
- Port conflict: launcher tries the next free port; use printed URL, export/import if changing ports.
- 401/403: check the API key or provider authorization.
- 400/404: load models again; choose a supported text model and leave temperature at provider default if rejected.
- 429: quota or rate limit. Stop and resume after permitted; don't switch provider mid-run.
- No PDF support: run INSTALL_PDF.bat, restart; paste text instead if needed.
- Empty or incomplete model result: run stops; resume with same settings or export and start a new experiment if changing settings.
