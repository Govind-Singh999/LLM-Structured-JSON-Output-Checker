# LLM Structured JSON Output Checker

**GOVIND AI LABS — Govind Singh Kushwah**

Check fictional model text for a single strict JSON object, required top-level keys and exact primitive types.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Reject duplicate keys at any nesting level, nonfinite numbers, markdown wrappers and unexpected top-level fields. Reports errors without echoing model text. Does not repair model output or implement full JSON Schema.

## Research Context and Attribution

- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) — register #55, reported license: MIT; research reference only.
- [ollama/ollama](https://github.com/ollama/ollama) — register #59, reported license: MIT; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
