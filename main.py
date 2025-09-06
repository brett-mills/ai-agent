import os
import sys
from dotenv import load_dotenv
from google import genai

def main(prompt):
    # load .env file and get the API key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    # create a client using the API key
    client = genai.Client(api_key=api_key)

    # ask a question
    # returns a GenerateContentResponse object
    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=prompt
    )

    # show the content already!
    print(f"Response:\n{response.text}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <prompt to llm>")
        sys.exit(1)
    prompt = sys.argv[1]
    main(prompt)