# gemini-chatbot
Python-based chatbot integrated with Google Gemini API.

# Gemini API-Based Chatbot

**Developed by: Karthik M.**

## Project Overview

A Python-based chatbot integrated with Google's Gemini API to generate real-time AI-powered responses based on user prompts.

The chatbot supports continuous interactions and maintains conversation context using Gemini's interaction history.

## Features

- Real-time AI-generated responses using Gemini API.
- Secure API key management using environment variables.
- Continuous prompt-based conversations.
- Conversation context using previous interaction IDs.
- Empty input validation.
- API error handling.
- Simple terminal-based user interface.
- Exit functionality.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- VS Code

## Project Structure

```text
gemini-chatbot/
│
├── app.py
├── settings.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/karthikm-ai/gemini-chatbot.git
```

### 2. Navigate to the Project Folder

```bash
cd gemini-chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```powershell
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
```

Keep your API key private. Never upload the `.env` file to GitHub.

### 7. Run the Application

```bash
python app.py
```

## How to Use

1. Run the application.
2. Enter a prompt in the terminal.
3. Receive an AI-generated response.
4. Continue the conversation with follow-up prompts.
5. Type `exit`, `quit`, or `bye` to close the chatbot.

## Testing

The chatbot was tested using 50 sample prompts covering:

- General conversations
- Python programming
- Artificial Intelligence
- Machine Learning
- Generative AI
- Gemini API and chatbot concepts
- RAG and vector databases

## Author

**Karthik M.**

GitHub: [karthikm-ai](https://github.com/karthikm-ai)

---

*This project was developed as part of my Generative AI learning journey.*
