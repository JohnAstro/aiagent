import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

def call_function(function_call_part, verbose=False):
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }
    function_name = function_call_part.name
    kwargs = dict(function_call_part.args)
    kwargs.setdefault("working_directory", "./calculator")
    function = function_map.get(function_name)

    if verbose:
        print(f"Calling function: {function_name}({kwargs})")
    else:
        print(f" - Calling function: {function_name}")

    if not function:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"}
                )
            ]
        )
    
    try:
        result = function(**kwargs)
        safe = "" if result is None else str(result)
        is_err = safe.startswith("Error:")
        payload = {"error": safe} if is_err else {"result": safe}
        return types.Content(
            role="tool",
            parts=[types.Part.from_function_response(name=function_name, response=payload)],
        )
    except Exception as e:
        return types.Content(
            role="tool",
            parts=[types.Part.from_function_response(name=function_name, response={"error": str(e)})],
        )

def main():
    try:
        if len(sys.argv) == 1:
            raise Exception("prompt not provided")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    verbose = False
    if "--verbose" in sys.argv:
        verbose = True

    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
When asked to fix a bug, do not create a new file. Find the bug within the files of the working directory, and fix it.
"""
    user_prompt = sys.argv[1]
    messages = [
        types.Content(
            role="user", 
            parts=[types.Part(text=user_prompt)]
            ),
    ]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    try:
        # Loop call for agent's funciton call plan
        for i in range(20):
            response = client.models.generate_content(model="gemini-2.0-flash-001", 
                                                    contents=messages,
                                                    config=types.GenerateContentConfig(
                                                        tools=[available_functions], system_instruction=system_prompt
                                                        ),
                                                    )

            if response.candidates:
                for candidate in response.candidates:
                    messages.append(candidate.content)

            if verbose:
                    print(f"User prompt: {user_prompt}")
                    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

            if response.function_calls:
                for function_call_part in response.function_calls:
                    function_call_result = call_function(function_call_part, verbose)

                    if "error" in function_call_result.parts[0].function_response.response:
                        messages.append(function_call_result)
                    else:
                        messages.append(
                            types.Content(
                                role="user",
                                parts=function_call_result.parts
                            )
                        )
                continue

            if response.text:
                print(f"Final Response: {response.text}")
                break

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
