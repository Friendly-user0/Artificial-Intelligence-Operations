import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load secret environment keys from .env file
load_dotenv()

# Initialize the official Gemini Client
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("⚠️ WARNING: GEMINI_API_KEY is not set in your .env file!")
client = genai.Client(api_key=api_key)

app = FastAPI(title="Shin's Custom AI Terminal")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatPayload(BaseModel):
    message: str

@app.get('/', response_class=HTMLResponse)
def render_home():
    """Serves your custom terminal interface using zero-dependency file streams"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    template_path = os.path.join(current_dir, "templates", "index.html")
    
    try:
        with open(template_path, "r", encoding="utf-8") as f:
            html_content = f.read()
        return HTMLResponse(content=html_content)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Frontend layout template file missing.")

@app.post('/api/chat')
async def handle_chat(payload: ChatPayload):
    """Securely hooks into Gemini 2.5 Flash to generate responses with custom system persona rules"""
    user_input = payload.message
    
    if not user_input.strip():
        raise HTTPException(status_code=400, detail="Message cannot be blank")

    try:
        # Generate content with a system instruction that fits your cyberpunk look
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=user_input,
            config=types.GenerateContentConfig(
                system_instruction="You are Core, an elite AI terminal assistant. Keep responses sleek, clear, highly accurate, and technical when needed. Match the user's intelligence and style."
            )
        )
        
        return JSONResponse(content={"response": response.text})
        
    except Exception as e:
        print(f"Gemini API Error: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch response from Gemini Core Engine.")