import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(20):
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    # Add candidates to conversation history
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    # Check if there are function calls to handle
    if response.function_calls:
        function_responses = []
        for fc in response.function_calls:
            function_call_result = call_function(fc, verbose=args.verbose)

            if not function_call_result.parts:
                raise Exception("No parts in function call result")
            if function_call_result.parts[0].function_response is None:
                raise Exception("No function response in function call result")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("No response in function call result")

            function_responses.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        # Add function results to messages for next iteration
        messages.append(types.Content(role="user", parts=function_responses))
    else:
        # No function calls - this is the final response
        print(f"Final response:\n{response.text}")
        break
else:
    # Max iterations reached without a final response
    print("Error: Maximum iterations reached without a final response from the model.")
    sys.exit(1)

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
