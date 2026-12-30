
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

# Import original LLM configuration
from personal_ChatBot import client, model, system_prompt


# Initialize FastAPI
app = FastAPI(
    title="Personal AI Assistant",
    version="1.0.0"
)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Request model
class ChatRequest(BaseModel):

    message: str

    history: list[dict[str, str]] = Field(
        default_factory=list
    )


# Home route
@app.get("/")
def home():

    return {
        "status": "Personal AI Backend Running"
    }


# Streaming Chat Route
@app.post("/chat")
def chat(request: ChatRequest):

    user_message = request.message.strip()

    if not user_message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    # Language matching instructions
    language_instruction = """
    LANGUAGE MATCHING RULES:

    1. Always identify the language and writing style of the
       user's latest message.

    2. If the user asks in English, respond in English.

    3. If the user asks in Hindi using Devanagari script,
       respond in Hindi using Devanagari script.

    4. If the user asks in Hinglish (Hindi written in Roman
       script mixed with English), respond in natural Hinglish
       using Roman script.

    5. If the user mixes Hindi and English, follow the
       dominant language and writing style of their message.

    6. Do not unnecessarily switch languages in the middle
       of a response.

    7. Maintain the same language and writing style throughout
       the complete answer, including examples and explanations.

    8. Use simple, natural and conversational language.

    9. The latest user message determines the response language.
       Do not blindly follow the language of previous messages.

    10. These language rules must not override your existing
        profile restrictions, factual accuracy rules or
        instructions about answering only from Aman's profile.
    """

    # Start with original system prompt and language rules
    messages = [
        {
            "role": "system",
            "content": system_prompt + "\n\n" + language_instruction
        }
    ]

    # Add previous conversation
    for item in request.history:

        role = item.get("role")
        content = item.get("content")

        if (
            role in ["user", "assistant"]
            and isinstance(content, str)
            and content.strip()
        ):

            messages.append({
                "role": role,
                "content": content
            })

    # Add current user message
    messages.append({
        "role": "user",
        "content": user_message
    })

    # Generate streaming response
    def generate_response():

        stream = client.chat.completions.create(

            model=model,

            messages=messages,

            temperature=0.7,

            stream=True
        )

        for chunk in stream:

            content = chunk.choices[0].delta.content

            if content:
                yield content

    return StreamingResponse(

        generate_response(),

        media_type="text/plain"
    )
