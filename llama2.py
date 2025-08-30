import json 
import boto3

prompt = """
Act like Shakespeare and compose a poem about machine learning.
"""

bedrock = boto3.client(service_name="bedrock-runtime")

payload = {
    "prompt": "[INST]" + prompt + "[/INST]",
    "max_gen_len": 512,
    "temperature": 0.5,
    "top_p": 0.9
}

body = json.dumps(payload)
model_id = "meta.llama2-70b-chat-v1"

response = bedrock.invoke_model(
    modelId=model_id,
    contentType="application/json",
    accept="application/json",
    body=body
)

response_body = json.loads(response.get("body").read())
response_text = response_body["generation"]
print(response_text)
