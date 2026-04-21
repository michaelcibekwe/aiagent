import os
import argparse
from google import genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("API Key not found")
parser = argparse.ArgumentParser(description="AI Agent")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()
client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model='gemini-2.5-flash', contents=args.user_prompt
)
if not response.usage_metadata:
    raise RuntimeError("Usage Metadata not found")
print("User Prompt: Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
print(f"Response: {response.text}")
