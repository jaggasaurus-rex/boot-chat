import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from functions.call_function import available_functions, call_function
from functions.generate_content import generate_content

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("There was no API Key provided")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    for _ in range(20):
        response = generate_content(client, messages, args.verbose)
        
        if response.candidates:
            for i in response.candidates:
                if i.content:
                    messages.append(i.content)

        if not response.function_calls:
            print("Final Response:")
            print(response.text)
            return

        function_call_results = []
        
        for function in response.function_calls:
            result = call_function(function, args.verbose)
            if (
                not result.parts
                or not result.parts[0].function_response
                or not result.parts[0].function_response.response
            ):
                raise RuntimeError(f"Empty function response for {function.name}")
            
            if args.verbose:
                print(f"-> {result.parts[0].function_response.response}")
            function_call_results.append(result.parts[0])

        messages.append(types.Content(role="user", parts=function_call_results))

    print("Agent failed to complete within the maximum number of iterations.")
    raise SystemExit(1)

if __name__ == "__main__":
    main()