
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize client
client = OpenAI(
    base_url="https://coarena.ai/api/v1",
    api_key=os.getenv("COARENA_API_KEY")
)

# Send request to Ergo 1.0
response = client.chat.completions.create(
    model="ergo-1-0",
    messages=[
        {
            "role": "user",
            "content": "Explain artificial intelligence in simple words."
        }
    ]
)

# Print response
print(response.choices[0].message.content)
