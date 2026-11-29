# I Asked AI to Summarize Its Own Summary Five Times: Measuring Semantic Drift and Uncertainty Loss
*EvidenceTrace — a controlled comparison of conventional and source-grounded LLM pipelines*  
M Charan Sai Teja | Group 1 — Large Language Models

**Draft pending live tests.** This manuscript describes the implemented design; actual model outputs, reviewed metrics, screenshots and conclusions must be inserted after testing. No simulated result is presented as research. If the actual experiment uses a different stage count, adjust the title.

## Why I built EvidenceTrace
A sentence can be perfectly fluent and still misrepresent its source. My theoretical article on the AI telephone effect examined how repeated transformations can remove the conditions and uncertainty that define a statement. For this companion implementation, I wanted to examine that problem through a controlled comparison rather than a general chatbot demonstration. EvidenceTrace asks whether giving each summarization stage access to the original source helps preserve essential evidence.

The question is not whether one model is universally better than another. It is whether two workflows with the same model and task differ when one retains the original evidence and the other does not. My hypothesis is that original-source access can reduce omission and distortion, although it may require more tokens and does not guarantee faithful output.

## Tools and architecture
The application uses Python's standard-library HTTP server and a custom HTML, CSS and JavaScript frontend. It calls Gemini or Groq through their REST APIs and discovers available models when a key is provided. It runs locally without a mandatory database service or frontend build step. Optional pypdf support extracts text from PDFs. The data layer consists of an annotated JSON dataset and exported experiment records; the interface keeps the current run in local browser storage.

The two pipelines share a summarization instruction and target length. The conventional branch takes only the previous generated summary after stage one. The grounded branch takes the previous summary and the original passage. Both outputs are recorded, evaluated against the original annotations and visualized. This is direct source access, not a demonstration of vector retrieval or automated factual proof.

[Insert actual application overview screenshot and caption here.]

## Building the dataset
The bundled dataset contains 20 fictional passages spanning education, science, business, technology and policy. Each passage includes explicit reference attributes, such as sample size, quantitative limits, uncertainty or conditions. I used synthetic material because the reference answers can be established directly from the text without relying on external facts. For example, one passage describes a preliminary 50-student study and a possible gain of up to 15% under supervised learning conditions. Those qualifications form distinct evaluation attributes.

## Implementation
The backend constructs a prompt from the previous summary. The difference between the two methods is an additional source reference in the grounded prompt. The API adapter returns the generated text, reported token counts, model identifier and measured latency. The browser maintains a separate chain for each method and stores each stage before moving forward. A failed request does not erase completed results.

```python
# From app.py
context = f'CURRENT TEXT:\n{previous}'
if mode == 'grounded':
    context += f'\n\nORIGINAL SOURCE (authoritative reference):\n{source}'
```

The scoring function first checks each attribute using explicit regular-expression patterns. These are proxies, not semantic truth. For instance, the presence of the number 15 and the phrase “up to” does not necessarily prove that the sentence preserved the original quantitative meaning. The interface therefore allows manual judgments of retained, missing or distorted to override the automatic check. This separates fast screening from accountable evaluation.

[Insert screenshot of actual paired outputs and attribute review.]

## Experimental protocol
Use an identical model, target word count, stage count and temperature setting for both branches. Record the actual model versions and completion status. The primary measure is required-attribute retention: the number of correctly retained annotations divided by the number of required annotations. Secondary measures include uncertainty, condition and numerical retention, word counts, latency and provider-reported tokens. Report averages over completed paired trials only. Repeat if quota permits; report the true sample size and number of replicates.

## Results
[Replace this section with the actual table and configuration exported by EvidenceTrace. Specify how many checks were manually reviewed. Insert chart screenshot. Never substitute offline demo values.]

## Analysis and challenges
[Discuss at least one real example from the exports. Quote only the relevant synthetic source and model outputs; explain precisely which qualification was retained, omitted or altered. Compare the two methods using observed paired results. Discuss any model errors or rate limits actually encountered. If the hypothesis is not supported, report that honestly.]

## Limitations and future scope
The test dataset is small and synthetic. Regex patterns cannot reliably recognize every paraphrase, and manual judgments can be subjective. A word target may not be met equally by both workflows. Provider latency and model versions may vary, and the grounded prompt is longer. These findings should therefore be interpreted within the tested configuration rather than generalized to all LLMs. A future extension could use independent reviewers, larger corpora and retrieval of source excerpts instead of providing the full source.

## Conclusion
[Write the conclusion from actual results, including whether access to original evidence helped and what costs or failures remained. Link to the theoretical companion article and published GitHub repository.]

## References
- Maynez et al. (2020), On Faithfulness and Factuality in Abstractive Summarization: https://aclanthology.org/2020.acl-main.173/
- Lewis et al. (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks: https://arxiv.org/abs/2005.11401
- Min et al. (2023), FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation: https://aclanthology.org/2023.emnlp-main.741/
- Google Gemini API documentation: https://ai.google.dev/api/generate-content
- Groq API documentation: https://console.groq.com/docs/api-reference

Disclosure: This project and draft were prepared with AI assistance. Review the manuscript and results personally before publishing, and disclose assistance as appropriate.
