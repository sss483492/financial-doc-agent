import boto3, json
from langchain_aws.embeddings import BedrockEmbeddings


def call_haiku(prompt):
    bedrock_client = boto3.client("bedrock-runtime", region_name="us-east-1")
    response = bedrock_client.invoke_model(
        modelId="arn:aws:bedrock:us-east-1:612877740149:inference-profile/global.anthropic.claude-haiku-4-5-20251001-v1:0",
        body=json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 512,
            "temperature": 0.3,
            "system": "You are an assistant, an intelligent assistant that provides accurate, concise, and context-aware answers.",
            "messages": [{"role": "user", "content": prompt}]
        })
    )
    result = json.loads(response["body"].read())
    return result["content"][0]["text"]

def get_embedding_model():
    return BedrockEmbeddings(model_id="amazon.titan-embed-text-v2:0")