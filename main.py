import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from functions.call_function import available_functions, call_function
from config import MAX_ITERS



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

    for _ in range(MAX_ITERS):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")

    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)
            
    
    #API call
def generate_content(client, messages, verbose):

    response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
                )
 
    #Response handling and print
    if not response.usage_metadata:
        raise RuntimeError("Gemini API response appears to be malformed")
    if verbose:        
        #print("User prompt:",args.user_prompt)
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if not response.function_calls:
        return response.text   
    
    function_calls_results_list = []
    
    for func in response.function_calls:
        
        function_call_result = call_function(func,verbose)
        if not function_call_result.parts or not function_call_result.parts[0].function_response or not function_call_result.parts[0].function_response.response:
            raise RuntimeError (f"Empty result for function call {func.name}")

        
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_calls_results_list.append(function_call_result.parts[0])    
    messages.append(types.Content(role="user", parts=function_calls_results_list))

if __name__ == "__main__":
    main()
