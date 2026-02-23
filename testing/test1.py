import os
from dotenv import load_dotenv
from mistralai import Mistral

load_dotenv()
client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))
# print("KEY:", os.getenv("MISTRAL_API_KEY"))
inputs = [
    {"role":"user","content":"Hello!"}
]

response = client.beta.conversations.start(
    agent_id="ag_019c8a95906576c8ac085c2158a11323",
    inputs=inputs,
)

print(response)