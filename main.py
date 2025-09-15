import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.schemas import ALL_SCHEMAS
from functions.system_prompt import SYSTEM_PROMPT
from functions.process_model_response import process_model_response

def main(user_prompt, verbose=False):
    # load .env file and get the API key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    # create a client using the API key
    client = genai.Client(api_key=api_key)

    # this will act as our context storage - all the messages we've sent to the llm
    # for now, it's a one-shot history but that will change later
    # this is passed as `contents` in `generate_content`
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)])
    ]

    # define functions available to the llm
    available_functions = types.Tool(function_declarations=ALL_SCHEMAS)

    for i in range(20):
        try:
            # ask a question
            # returns a GenerateContentResponse object
            response = client.models.generate_content(
                model='gemini-2.0-flash-001',
                contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=SYSTEM_PROMPT),
            )
            result = process_model_response(response, messages, verbose)
            is_finished = result["is_finished"]

            if is_finished:
                # show extra content if --verbose provided
                if verbose:
                    print(f"User prompt: {user_prompt}")
                    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
                break

            # set messages equal to the updated messages object
            # returned from process_model_response
            messages = result["model_messages"]
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2 or len(sys.argv) > 3 or (len(sys.argv) == 3 and sys.argv[2] != "--verbose"):
        print("Usage: python3 main.py \"prompt to llm\" --verbose")
        sys.exit(1)

    prompt = sys.argv[1]
    verbose = len(sys.argv) == 3

    main(prompt, verbose)
    #main("how does the calculator render results to the console?", True)