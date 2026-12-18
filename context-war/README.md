# Context War Agent

`POST /api/context-war` takes `{case_id, question, documents:[{id, text}]}` and returns
`{decision: eligible|ineligible|insufficient_info, evidence: [up to 5 doc IDs]}`.

## Deploy on Render (free)
1. Push this repo to GitHub.
2. On render.com: New > Web Service > connect the repo (it reads render.yaml).
3. Add environment variable `ANTHROPIC_API_KEY`.
4. Submit `https://<your-app>.onrender.com/api/context-war`.

## Run locally
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY=...
    uvicorn main:app --port 8000
    python test_demo.py
