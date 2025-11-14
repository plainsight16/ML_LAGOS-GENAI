from google import genai
import argparse

client = genai.Client()

def query(client, question:str) -> str | None:
    try:
        response = client.models.generate_content(
        model="gemini-2.5-flash", contents=question
        )
        return response.text

    except Exception as e:
        message = str(e)

        if "429" in message or "rate" in message.lower():
            return "Error: Rate limit exceeded. Please wait and try again."

        if "401" in message or "permission" in message.lower() or "key" in message.lower():
            return "Error: Invalid or missing API key."

        return f"Unexpected error: {message}"


def main():
    parser = argparse.ArgumentParser(description="GenAi app")
    parser.add_argument("question", type=str, help="Enter question here")
    args = parser.parse_args()

    print(f"Question:{args.question}")
    print(f"Answer: {query(client, args.question)}")



if __name__ == "__main__":
    main()