import os
import argparse
from google import genai
from dotenv import load_dotenv
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("API Key not found")
parser = argparse.ArgumentParser(description="AI Agent")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model='gemini-2.5-flash', 
    contents=messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
)
if not response.usage_metadata:
    raise RuntimeError("Usage Metadata not found")
function_results = []
if response.function_calls:
    for function_call in response.function_calls:
        function_call_result = call_function(function_call, args.verbose)
        if not function_call_result.parts:
            raise Exception("Parts doesn't exist")
        if not function_call_result.parts[0].function_response:
            raise Exception("Function response doesn't exist")
        if not function_call_result.parts[0].function_response.response:
            raise Exception("Response doesn't exist")
    function_results.append(function_call_result.parts[0])
    if args.verbose:
        print(f"-> {function_call_result.parts[0].function_response.response}")
else:
    print(f"Response: {response.text}")
