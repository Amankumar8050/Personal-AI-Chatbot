# Personal AI Chatbot

A personal chatbot that allows users to interact with my portfolio through conversations. It provides information about my education, technical skills, projects, and experience based on the data I have provided.

## Features

- Answers questions related to my profile and projects.
- Uses personal information stored in a JSON file.
- Generates responses using the Groq API.
- Supports streaming responses.
- Maintains chat history using LocalStorage.
- Simple and responsive chat interface.

## Technologies Used

- Python
- FastAPI
- JavaScript
- HTML & CSS
- Groq API
- JSON
- LocalStorage

## How It Works

The chatbot takes a user's question from the frontend and sends it to the backend. The backend processes the request and uses the Groq API to generate a response based on my profile information and system instructions. The generated response is then displayed in the chat interface.

## Run Locally

1. Clone the repository.

```bash
git clone https://github.com/Amankumar8050/Personal-AI-Chatbot.git
```

2. Install the required dependencies.

```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your API key.

```env
GROQ_API_KEY=your_api_key
```

4. Start the backend server.

```bash
uvicorn main:app --reload
```

5. Open the frontend in your browser.

## Links

- Live Demo: [Personal AI Chatbot](https://personal-ai-chatbot-hazel.vercel.app/)
- GitHub: [Source Code](https://github.com/Amankumar8050/Personal-AI-Chatbot)

## Author

Aman Kumar

B.Tech CSE (AI/ML)
