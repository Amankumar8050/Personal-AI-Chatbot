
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

    # Start with original system prompt
    messages = [
        {
            "role": "system",
            "content": system_prompt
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
