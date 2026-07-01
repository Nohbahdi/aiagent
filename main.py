import os
import sys
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("Api key not found")

#result_list = []

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages: list[types.Content] = [
    types.Content(
        role="user",
        parts=[types.Part(text=args.user_prompt)]
    )
]

'''
def call_agent():

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0,
            ), 
    )

    if len(response.candidates) > 0:
        for item in response.candidates:
            messages.append(item.content)

    #print("Hello from aiagent!")
    if response.usage_metadata == None:
        raise RuntimeError("No usage metadata found")
    if args.verbose:
        print("User prompt: " + args.user_prompt)
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    if response.function_calls:
        result_list = []
        for item in response.function_calls:
            #print(f"Calling function: {item.name}({item.args})")
            func_result = call_function(item, verbose=True)
            if len(func_result.parts) == 0:
                raise Exception("Error: Parts list is empty")
            if func_result.parts[0].function_response == None:
                raise Exception("Error: Result is None type")
            if func_result.parts[0].function_response.response == None:
                raise Exception("Error: Result is None type")
            result_list.append(func_result.parts[0])
            if args.verbose:
                print(f"-> {func_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=result_list))
    else:
        return response.text
'''

def main():
    for _ in range(20):
        #response = call_agent()
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0,
            ), 
        )

        if len(response.candidates) > 0:
            for item in response.candidates:
                messages.append(item.content)

        #print("Hello from aiagent!")
        if response.usage_metadata == None:
            raise RuntimeError("No usage metadata found")
        if args.verbose:
            print("User prompt: " + args.user_prompt)
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if response.function_calls:
            result_list = []
            for item in response.function_calls:
                #print(f"Calling function: {item.name}({item.args})")
                func_result = call_function(item, verbose=True)
                if len(func_result.parts) == 0:
                    raise Exception("Error: Parts list is empty")
                if func_result.parts[0].function_response == None:
                    raise Exception("Error: Result is None type")
                if func_result.parts[0].function_response.response == None:
                    raise Exception("Error: Result is None type")
                result_list.append(func_result.parts[0])
                if args.verbose:
                    print(f"-> {func_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=result_list))
        else:
            print(response.text)
            break
        if _ == 20:
            sys.exit(1)
    
    


if __name__ == "__main__":
    main()
