# Live experiment evidence

Two paired, five-stage runs of synthetic passage ET-01, performed on 29 November 2026 (UTC). Each run includes the original JSON, CSV and application screenshot. Scores below are **automatic regex-based attribute-retention proxies**, not validated semantic accuracy.

| Run | Requested model | Returned model | Word limit | Final conventional | Final grounded |
|---|---|---|---:|---:|---:|
| 01 | gemini-3.5-flash | gemini-3.6-flash | 35 | 100% | 100% |
| 02 | gemini-3.1-flash-lite | gemini-3.1-flash-lite | 15 | 40% | 60% |

Run 01 used a limit exceeding the 31-word source, so compression pressure was low. Run 02 lost the qualifier “up to” in the first stage, and the conventional chain later omitted supervision. The grounded chain restored “up to” at stages 3 and 4 but lost it again at stage 5. Some grounded outputs also changed the subject from the platform to supervised learning. The regex checks failed to recognize “unproven” as a paraphrase of “not established”; the original exports are intentionally preserved unchanged.

The runs use different model versions; their differences cannot be attributed exclusively to compression. Within each run, both architectures use the same model and limit. One passage and one replicate per condition make this an exploratory case study rather than a generalizable benchmark. No manual judgments were entered in the original exports.

- [Run 01](experiment_01/run.json) · [CSV](experiment_01/results.csv) · [Screenshot](experiment_01/screenshot.webp)
- [Run 02](experiment_02/run.json) · [CSV](experiment_02/results.csv) · [Screenshot](experiment_02/screenshot.webp)
