import requests
import os
from openai import AzureOpenAI
import dotenv

dotenv.load_dotenv()

# Replace with your Azure OpenAI endpoint and API key
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "")
api_key = os.getenv("OPENAI_API_KEY", "")
api_version = os.getenv("AZURE_OPENAI_API_VERSION", "")

if not endpoint or not api_key:
    raise ValueError("Please set the AZURE_OPENAI_ENDPOINT and OPENAI_API_KEY environment variables.")


modelname  = "gpt-5"
deployment_name = "gpt-5"

# Initialize the Azure OpenAI client

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=api_key,
)

response = client.chat.completions.create(
    messages=[
        {"role": "user", "content": "Hello, who won the world cup in 2018?"}
    ],max_completion_tokens=16384,
    model=deployment_name
)

print(response.choices[0].message.content)