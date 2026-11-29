# Actual application workflow

```mermaid
flowchart TD
 A[Select annotated passage and model] --> B[Initialize independent chains]
 B --> C[Conventional prompt: previous text]
 B --> D[Grounded prompt: previous text plus original source]
 C --> E[Selected LLM API]
 D --> F[Same selected LLM API]
 E --> G[Store response and request metadata]
 F --> G
 G --> H[Regex attribute screening]
 H --> I{More stages?}
 I -->|Yes| B
 I -->|No| J[Manual evidence review]
 J --> K[Paired stage metrics and export]
```

Each chain receives its own previous response. The original source and attribute annotations remain fixed. The application performs regex screening plus optional manual review, not a guaranteed semantic validator. If an API request fails, the run pauses with previously completed records intact. The conceptual architecture in the theoretical article is a broader proposed design.
