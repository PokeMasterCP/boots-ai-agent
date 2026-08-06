import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import SYSTEM_PROMPT, MAX_ITERATIONS
from call_function import available_functions, call_function

def main():
    # Setup API Key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit(
            "GEMINI_API_KEY is not set. Copy .env.example to .env and add your key."
        )
    client = genai.Client(api_key=api_key)

    # Argument Validation
    if len(sys.argv) < 2:
        sys.exit('Usage: python3 main.py "<your prompt>" [--verbose]')

    verbose = "--verbose" in sys.argv

    user_prompt = sys.argv[1]
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    
    for _ in range(MAX_ITERATIONS):
        try:
            response = generate_content(client, messages, verbose)
        except Exception as e:
            sys.exit(f"Error: {e}")

        if response:
            print(f"\n\nFinal Response: {response}")
            return

    print(f"Gave up after {MAX_ITERATIONS} steps without a final response.")

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001", contents=messages,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT,
                                           tools=[available_functions])
    )

    for candidate in response.candidates:
        messages.append(candidate.content)

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if not response.function_calls:
        return response.text
    
    for function_call in response.function_calls:
        function_result = call_function(function_call, verbose)

        if (
            not function_result.parts
            or not function_result.parts[0].function_response
        ):
            raise Exception("Empty function call result")

        messages.append(types.Content(parts=function_result.parts, role="user"))

        if verbose:
            print(f"-> {function_result.parts[0].function_response.response}")

    # None tells main() to loop: the model still owes us a final answer.
    return None


if __name__ == '__main__':
    main()