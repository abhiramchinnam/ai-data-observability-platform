from __future__ import annotations
import json
import boto3
from openai import OpenAI
from common.config import env
def call_openai(prompt: str) -> dict:
    client = OpenAI(api_key=env("OPENAI_API_KEY"))
    response = client.responses.create(model=env("OPENAI_MODEL","gpt-4o-mini"), input=prompt, temperature=0.2)
    text = response.output_text
    try: return json.loads(text)
    except Exception:
        return {"summary":text,"likely_cause":"Needs manual review","business_impact":"Potential downstream reporting impact","recommendation":"Inspect upstream dataset and rerun the affected pipeline.","severity":"MEDIUM"}
def call_bedrock(prompt: str) -> dict:
    client=boto3.client("bedrock-runtime", region_name=env("AWS_REGION","us-east-1"))
    model_id=env("BEDROCK_MODEL_ID","anthropic.claude-3-haiku-20240307-v1:0")
    body={"anthropic_version":"bedrock-2023-05-31","max_tokens":500,"temperature":0.2,"messages":[{"role":"user","content":prompt}]}
    response=client.invoke_model(modelId=model_id, body=json.dumps(body))
    payload=json.loads(response["body"].read())
    text=payload["content"][0]["text"]
    try: return json.loads(text)
    except Exception:
        return {"summary":text,"likely_cause":"Needs manual review","business_impact":"Potential downstream reporting impact","recommendation":"Inspect upstream dataset and rerun the affected pipeline.","severity":"MEDIUM"}
def explain_incident(prompt: str) -> dict:
    if str(env("USE_BEDROCK","false")).lower() == "true": return call_bedrock(prompt)
    return call_openai(prompt)
