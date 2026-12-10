import os
from dotenv import load_dotenv
from openai import OpenAI, APIError, AuthenticationError, RateLimitError

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-6.2-sol")

if not api_key:
    raise SystemExit(
        "OPENAI_API_KEY is missing. Add it to your .env file. "
        "See .env.example."
    )

client = OpenAI(api_key=api_key)

# Keep recent messages so the chatbot can remember the conversation.
conversation = []

SYSTEM_INSTRUCTIONS = (
    "You are a friendly AI tutor. Explain concepts clearly, "
    "use simple examples, and keep answers useful."
)

def stream_reply(user_message: str) -> str:
    """Send the conversation to the model and print its reply as it arrives."""
    conversation.append({"role": "user", "content": user_message})

    print("\nAI: ", end="", flush=True)
    collected_text = []

    try:
        stream = client.responses.create(
            model=model,
            instructions=SYSTEM_INSTRUCTIONS,
            input=conversation,
            stream=True,
        )

        for event in stream:
            if event.type == "response.output_text.delta":
                print(event.delta, end="", flush=True)
                collected_text.append(event.delta)

        print()
        answer = "".join(collected_text)

        if answer:
            conversation.append({"role": "assistant", "content": answer})
        else:
            print("(The model returned no text.)")

        return answer

    except AuthenticationError:
        conversation.pop()
        print("\nAuthentication failed. Check your API key in .env.")
    except RateLimitError:
        conversation.pop()
        print("\nRate limit or quota reached. Check your API account and billing.")
    except APIError as error:
        conversation.pop()
        print(f"\nOpenAI API error: {error}")
    except Exception as error:
        conversation.pop()
        print(f"\nUnexpected error: {error}")

    return ""

def main():
    print("=" * 48)
    print("             MY AI STREAMING CHATBOT")
    print("=" * 48)
    print(f"Model: {model}")
    print("Type 'exit' to quit, or 'clear' to reset conversation.\n")

    while True:
        try:
            question = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        if question.lower() in {"exit", "quit"}:
            print("Thank you for using My AI Streaming Chatbot!")
            break

        if question.lower() == "clear":
            conversation.clear()
            print("Conversation cleared.\n")
            continue

        stream_reply(question)
        print()

if __name__ == "__main__":
    main()
