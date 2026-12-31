# Plan maintenance reviews with a human approval gate

Python 3.12, standard library only. No API keys or network access required.

Run tests from this directory with `python3 test_app.py`. Run `python3 app.py --help` for arguments.

This is a local implementation. Review inputs and results before operational use.

For a local browser interface, run `python3 ui.py` and open http://127.0.0.1:7860. The interface binds to localhost.

## Optional local model

With an installed Ollama model running on localhost, use `python3 local_agent.py --model YOUR_MODEL observations.json`. The file contains an array of objects with asset and severity fields. Suggestions require qualified human review. The app cannot perform maintenance or authorize work.

## How it works

Prepare maintenance inspection reviews. The local implementation supports prioritize observations and request human review, with optional local model summaries.

### Functional flow

```mermaid
flowchart TD
  I["Asset observations"] --> P["Severity filtering and task planning"]
  P --> O["Review queue and approval status"]
```

### Technical architecture

```mermaid
flowchart TD
  O["Asset observations"] --> S["Severity validation"]
  S --> P["Inspection task planner"]
  P --> Q["Human review queue"]
  P -. "Optional summary" .-> L["Local Ollama model"]
  L --> Q
```

| Component | Responsibility |
| --- | --- |
| Browser or CLI | Accept input and show results |
| Python planning workflow | Process the input |
| Optional local Ollama | Supply data or provide local storage |
| Human review remains required | Runtime boundary or constraint |

## Quick start

From local-app, run

```sh
python3 ui.py
# CLI: observations.json contains asset and severity fields
python3 app.py observations.json
```

Open http://127.0.0.1:7860 in your browser.

## Verification

Run `python3 test_app.py` from `local-app`.

## Limitations

The approval flag labels the review status. It does not authorize field work or execute maintenance. Model output may be inaccurate.
