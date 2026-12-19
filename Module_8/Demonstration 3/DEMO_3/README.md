# Module 8 — Demo 3: Parallel Research Fan-Out (`Send` API + Groq)

## Objective
Dynamically fan out a variable-length list of topics to parallel LangGraph worker nodes using the `Send` API, merge worker outputs with an `operator.add` reducer, and measure real wall-clock speedup versus sequential execution.

## How the Code Works
- **`send_fanout.py` & `app.py`**:
  - `ResearchState(TypedDict)`: Uses `Annotated[list[str], operator.add]` for `summaries` and `durations` so parallel workers safely append their results instead of overwriting each other.
  - `fan_out(state)`: Returns `[Send("research_topic", {"topic": t}) for t in state["topics"]]`, spawning one parallel `research_topic` worker per topic.
  - `research_topic(state)`: Calls Groq (`init_chat_model(os.getenv("MODEL_NAME", "openai/gpt-oss-120b"), model_provider="groq")`) to summarize one topic in 2 sentences and records worker duration.
  - `compile_report(state)`: Joins all worker summaries after the parallel fan-out completes and reports wall-clock vs. sequential speedup.

## Environment & Prerequisites
- **Python:** 3.12 (`.venv` with `langgraph`, `langchain`, `langchain-groq`, `python-dotenv`, `streamlit`)
- **Configuration:** `GROQ_API_KEY` and `MODEL_NAME=openai/gpt-oss-120b` in `.env`

## How to Run (PowerShell)
```powershell
cd "Module_8\Demonstration 3\DEMO_3"
$env:PYTHONIOENCODING = 'utf-8'
.\.venv\Scripts\python.exe send_fanout.py
.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8533
```

## How to Run (macOS/Linux)
```bash
cd "Module_8/Demonstration 3/DEMO_3"
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python send_fanout.py
.venv/bin/python -m streamlit run app.py --server.port 8533
```

Run Streamlit through the demo's `.venv` so `langchain` and `langgraph` are available. Do not launch `streamlit` with a system-level executable from a different Python environment.
