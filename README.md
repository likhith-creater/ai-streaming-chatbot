# AI Streaming Chatbot

A beginner-friendly command-line chatbot built with Python and the OpenAI Responses API. It prints the model's answer progressively as text chunks arrive (streaming) and keeps recent conversation context during the session.

## Features

- Streaming AI responses
- Multi-turn conversation context
- Clear conversation with `clear`
- Exit with `exit` or `quit`
- API key loaded from an environment file
- Basic authentication, quota, and API error handling

## Project structure

```text
ai-streaming-chatbot/
├── main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup (Windows / VS Code)

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Copy `.env.example` and rename the copy to `.env`.
6. Add your API key to `.env`:

   ```env
   OPENAI_API_KEY=your_real_api_key
   OPENAI_MODEL=gpt-6.2-sol
   ```

7. Run:

   ```powershell
   python main.py
   ```

Get an API key from the OpenAI developer platform. API usage is billed separately from a ChatGPT subscription. Check current model availability and pricing in your API account before running requests.

## Example

```text
MY AI STREAMING CHATBOT
Model: gpt-6.2-sol

You: Explain an API in simple words.

AI: An API is like a waiter in a restaurant...
```

The AI response appears progressively rather than waiting for the entire answer.

## What I learned and implemented

Today I learned:

- **LLM API:** lets an application send prompts to a language model and receive generated output.
- **API key:** authenticates the application with the API provider.
- **Environment variables:** keep secrets out of source code.
- **Streaming:** delivers generated text in chunks as it becomes available.
- **Conversation context:** sends earlier user and assistant messages so follow-up questions make sense.

I applied these concepts by building a Python chatbot that sends user messages to an LLM, streams the answer to the terminal, and preserves conversation history for the current session.

## Security

- Never commit `.env` or paste your API key into source code.
- `.env` is excluded by `.gitignore`.
- If a key is exposed, revoke it and create a new one.

## Troubleshooting

- **Missing API key:** confirm the file is named `.env` (not `.env.example`) and contains `OPENAI_API_KEY`.
- **Authentication error:** verify that the key is valid and active.
- **Quota / rate-limit error:** check API billing, available credits, and usage limits.
- **Model not found / unavailable:** change `OPENAI_MODEL` to a model enabled for your API account.

## Tech stack

Python · OpenAI Python SDK · Responses API · python-dotenv
