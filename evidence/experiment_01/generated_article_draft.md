# I Asked AI to Summarize Its Own Summary: Measuring Semantic Drift and Uncertainty Loss
By M Charan Sai Teja

> DRAFT — Live model observations. Review every claim and attach screenshots before publication.

## Problem and method
EvidenceTrace compares a conventional chain (previous summary only) with a source-grounded chain (previous summary plus original source). Both share the same instructions and word target. This tests the effect of original-source access, not RAG retrieval accuracy.

Provider: gemini; requested model: gemini-3.5-flash; actual returned model(s): gemini-3.6-flash. Stages: 5. Target: 35 words. Replicates: 1. Temperature: provider default. Source passages: 1. Completed outputs: 10/10. Final-stage complete pairs: 1.

## Observed results
Scores are mean per-output attribute retention over completed pairs, using manual judgments where supplied and regex proxies otherwise. Unreviewed scores are not semantic accuracy.

| Stage | Complete pairs | Conventional | Source-grounded |
|---:|---:|---:|---:|
| 1 | 1 | 100.0% | 100.0% |
| 2 | 1 | 100.0% | 100.0% |
| 3 | 1 | 100.0% | 100.0% |
| 4 | 1 | 100.0% | 100.0% |
| 5 | 1 | 100.0% | 100.0% |

Manual review: 0/10 outputs fully reviewed.
Final-stage uncertainty retention: 100.0% vs 100.0%.
Final-stage numerical retention: 100.0% vs 100.0%.

## Example outputs
Original: A preliminary study of 50 students suggests the learning platform may improve examination performance by up to 15% under supervised learning conditions. The results do not establish effectiveness in independent learning.

Conventional: A preliminary study of 50 students suggests the learning platform may improve exam performance by up to 15% under supervised conditions, but its effectiveness for independent learning is not established.

Grounded: A preliminary study of 50 students suggests the learning platform may improve examination performance by up to 15% under supervised conditions, but does not establish effectiveness in independent learning.

## Interpretation and limitations
The sample is synthetic and small. Regex checks may miss paraphrases or accept contradictory statements. Human review is necessary before making semantic claims. Provider settings and model versions can change. Source access can add tokens and latency; it is not a guarantee of factuality.

## Before publishing
Insert actual screenshots, verify results and discuss a concrete retained or lost qualifier, explain challenges actually encountered, link the GitHub repository and cite the theoretical article. Disclose AI assistance.