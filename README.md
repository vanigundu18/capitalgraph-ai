# CapitalGraph AI
CapitalGraph AI is an intelligent capital planning and contract management platform designed to help organizations automate financial obligations, forecast cash flow, and streamline milestone-based capital allocation. All demonstration data is synthetic.

## Run locally
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Demo
Inspect three synthetic contract obligations, review outstanding monthly cash demand, attest milestone verification and approval, and record a simulated release. Forecasts use integer cents; releases require both gates and sufficient remaining budget. The UI records evidence in a session-only audit log.

## Architecture
`engine.py` contains pure financial rules and typed obligations. `app.py` is a Streamlit interface. `tests/` verifies forecast arithmetic, duplicate rejection, and release gates. Run `python -m unittest discover -s tests -v`.

## Limitations and roadmap
This initial vertical slice uses manually seeded clauses, not AI extraction. It has no persistent database, authenticated roles, real payments, or actual graph database. Next: PDF extraction with server-side Gemini/Claude, exact quote verification and human review, PostgreSQL event ledger, graph relationships, read-only MCP tools, and deployment with authentication. Do not use for real capital decisions.
