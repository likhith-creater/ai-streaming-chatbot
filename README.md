# 🤖 AI Streaming Chatbot

A simple AI-powered chatbot built using Python and OpenAI API. This project demonstrates how to integrate Large Language Models into Python applications and display AI-generated responses in real time using streaming.

## 👨‍💻 Developer

**Likhith R**  
5th Semester – Information Science and Engineering (ISE)  
Don Bosco Institute of Technology (DBIT), Bengaluru

---

## 🎯 Project Objective

The main objective of this project is to understand how real-world AI applications communicate with Large Language Models using APIs.

Instead of waiting for the complete AI response, this chatbot displays responses progressively using streaming.

## 🚀 Features

- AI-powered chatbot
- LLM API integration
- Real-time streaming responses
- Secure API key management
- Conversation history
- Clear conversation option
- Error handling
- Interactive command-line interface

## 🛠️ Technologies Used

- Python
- OpenAI API
- OpenAI Python SDK
- Python-dotenv

## 📂 Project Structure

```text
ai-streaming-chatbot/
│
├── main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 📚 What I Learned Today

Today, I learned the following concepts as part of my AI Engineering learning journey:

### 1. LLM APIs
Learned how applications communicate with Large Language Models through APIs.

**Applied here:** Connected my Python application to an AI model using the OpenAI API.

### 2. API Keys
Learned how API keys authenticate applications when accessing external AI services.

**Applied here:** Used an API key to establish a secure connection with the AI service.

### 3. Environment Variables
Learned why sensitive information should not be hardcoded into source code.

**Applied here:** Stored my API key inside a `.env` file and loaded it using Python-dotenv.

### 4. Streaming
Learned how AI models generate responses progressively instead of returning the entire response at once.

**Applied here:** Implemented streaming so users can see AI responses as they are generated.

### 5. Conversation History
Learned how previous messages provide context for follow-up questions.

**Applied here:** Maintained conversation history so the chatbot can understand previous interactions.

### 6. API Error Handling
Learned how to handle authentication errors, API failures, and rate limits.

**Applied here:** Implemented exception handling to manage common API errors.

---

## 💡 What I Implemented

After learning these concepts, I applied them by building a working AI streaming chatbot.

The application:

1. Accepts questions from users.
2. Sends questions to an LLM through an API.
3. Receives AI-generated responses.
4. Displays responses progressively using streaming.
5. Maintains conversation context.
6. Allows users to clear conversations or exit.

## ▶️ How to Run

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project:

```bash
cd ai-streaming-chatbot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a template.

Add your API key:

```env
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=your_available_model
```

Run the application:

```bash
python main.py
```

**Note:** API usage may incur charges. ChatGPT subscriptions and API billing are separate.

## 🎓 Learning Journey

This project is part of my continuous journey towards becoming an AI Engineer.

My approach is simple:

**Learn a concept → Understand it → Implement it → Build a project → Push it to GitHub.**

I believe practical implementation is the best way to understand AI Engineering.

More projects and concepts coming soon!

---

⭐ If you find this project useful, feel free to explore and learn from it.
