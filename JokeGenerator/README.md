# LCEL structured joke generator

Generate a family-friendly joke about a topic and return it as a validated Pydantic object. This small command-line project demonstrates a LangChain Expression Language (LCEL) pipeline:

```text
ChatPromptTemplate | ChatGroq | PydanticOutputParser
```

The parsed output includes the topic, title, setup, punchline, humor style, and a 1–5 rating.

## Setup

From this directory, create and activate a virtual environment, then install the dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set your `GROQ_API_KEY`. The default model is `openai/gpt-oss-120b`; override it with `GROQ_MODEL_NAME` if desired. Keep `.env` private.

## Run

Pass a topic as a command-line argument:

```powershell
python -m joke_generator "space exploration"
```

Or omit the argument to enter a topic interactively:

```powershell
python -m joke_generator
```

## Test

The unit test uses a local mock model response and does not make an API call:

```powershell
python -m unittest discover -s tests
```
