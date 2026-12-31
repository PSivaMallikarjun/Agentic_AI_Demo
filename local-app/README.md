# Plan maintenance reviews with a human approval gate

Python 3.12, standard library only. No API keys or network access required.

Run tests from this directory with `python3 test_app.py`. Run `python3 app.py --help` for arguments.

This is a local implementation. Review inputs and results before operational use.

For a local browser interface, run `python3 ui.py` and open http://127.0.0.1:7860. The interface binds to localhost.

## Optional local model

With an installed Ollama model running on localhost, use `python3 local_agent.py --model YOUR_MODEL observations.json`. The file contains an array of objects with asset and severity fields. Suggestions require qualified human review. The app cannot perform maintenance or authorize work.
