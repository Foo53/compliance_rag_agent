# Compliance RAG Agent

## Source collection

Official reference documents for later RAG ingestion can be collected with:

```powershell
uv run python scripts/collect_sources.py
```

The script writes files under `data_sources/`:

- `ai_guidelines/`
- `privacy/`
- `copyright/`
- `security/`
- `government_ai/`
- `government_ai_use/`
- `data_governance/`
- `cloud_saas/`
- `service_terms/`
  - `anthropic/`
  - `google/`
  - `google_cloud/`
  - `microsoft/`
  - `openai/`
- `metadata.csv`
- `failed_sources.csv`

PDF and spreadsheet files are saved as-is. HTML pages are converted to simple
Markdown for local reference. `failed_sources.csv` records sources that could
not be fetched or whose official URL still needs confirmation.
