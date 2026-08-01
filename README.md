# Multi-LLM Experiment Cost Table

An English cost-planning page for the Multi-LLM replication and intervention experiments.

## Deployment

The Streamlit entry point is `app.py`. It embeds the original standalone HTML without rewriting its interface or calculation code.

```powershell
streamlit run app.py
```

The deployment uses OpenAI Direct API Standard-service, short-context prices and model-specific intervention-equivalent rounds:

- GPT-5.6 Sol, Terra, and Luna: 9,620 equivalent rounds.
- Claude Sonnet 5 and Fable 5: 7,820 API-compatible equivalent rounds; non-baseline temperature interventions are excluded.
