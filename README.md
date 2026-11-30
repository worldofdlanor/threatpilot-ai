# ThreatPilot AI

A small incident reporting prototype. A deterministic scoring function counts event categories, assigns a review priority and produces a structured report. An optional LLM adds a separate analyst note; it cannot change the score or take remediation actions.

```sh
python triage.py
python -m unittest -v
```

The default demo is offline. To test the optional API integration, set OPENAI_API_KEY in your environment and run python triage.py --ai. This can incur API charges. Never commit the key or send confidential telemetry.

Only aggregate event counts and priority are sent to the model. The live API path has not been tested; the unit tests use a mock client. Risk scoring is a lab heuristic, not a validated threat model.

Development note: AI-assisted implementation; reproducible examples and tests are included.
