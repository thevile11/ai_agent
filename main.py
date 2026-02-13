import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from functions.call_function import available_functions



def main():

    #Setup
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    #Argument handling
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    #API call
    response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
                )
    
    #Response handling and print
    if not response.usage_metadata:
        raise RuntimeError("Gemini API response appears to be malformed")
    if args.verbose:        
        print("User prompt:",args.user_prompt)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    

    if response.function_calls:
        for func in response.function_calls:
            print(f"Calling function: {func.name}({func.args})")
    else:
        print("Response:")
        print(response.text)
if __name__ == "__main__":
    main()
