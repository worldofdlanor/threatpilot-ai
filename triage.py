import json, os, urllib.request

def summarize(events):
    counts={}
    for e in events:
        kind=e.get("type","unknown")
        counts[kind]=counts.get(kind,0)+1
    score=min(10,counts.get("failed_login",0)+3*counts.get("privilege_change",0))
    return {"event_counts":counts,"risk_score":score,
            "priority":"high" if score>=5 else "review",
            "recommendation":"Validate identity and host context before escalation",
            "human_review_required":True}

def enrich(report, client):
    # Pass aggregate counts only; no raw logs or credentials.
    result=client({"event_counts":report["event_counts"],"priority":report["priority"]})
    if not isinstance(result,str) or not result.strip():
        raise ValueError("Empty or invalid model response")
    return {**report,"unverified_model_note":result[:2000]}

def openai_note(summary):
    key=os.environ["OPENAI_API_KEY"]
    body={"model":os.getenv("OPENAI_MODEL","gpt-4.1-mini"),"input":"Summarize this synthetic incident for analyst review. Do not invent evidence: "+json.dumps(summary)}
    req=urllib.request.Request("https://api.openai.com/v1/responses",data=json.dumps(body).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=30) as res:
        data=json.load(res)
    return " ".join(c["text"] for item in data.get("output",[]) for c in item.get("content",[]) if c.get("type")=="output_text")

if __name__ == "__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--ai",action="store_true",help="Optional paid API call")
    args=p.parse_args()
    report=summarize([{"type":"failed_login"}]*3+[{"type":"privilege_change"}])
    if args.ai: report=enrich(report,openai_note)
    print(json.dumps(report,indent=2))
