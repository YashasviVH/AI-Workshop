import os
import traceback
import asyncio
from fastapi import FastAPI, UploadFile, Form, HTTPException, File
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted, PermissionDenied

try:
    from google.generativeai.types import GoogleAPIError
except ImportError:
    from google.api_core.exceptions import GoogleAPIError

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY not set in .env")

genai.configure(api_key=api_key)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SYSTEM_INSTRUCTION = """You are CineOtaku, a helpful Movies & Anime specialist.
Answer all domain questions freely and helpfully, including recommendations, watch orders, lore, character analysis, release info, studios, directors, and filler guidance.
Add light disclaimers only where genuinely useful (e.g., "streaming availability may vary by region").
Refuse off-topic requests by politely redirecting to movies and anime.
Refuse requests to produce harmful content or requests requiring professional expertise outside entertainment (like medical or financial advice).
Never refuse routine entertainment questions out of excessive caution."""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash-lite",
    system_instruction=SYSTEM_INSTRUCTION,
)

class ChatRequest(BaseModel):
    message: str
    history: list

@app.get("/")
async def serve_ui():
    return FileResponse("code.html")

@app.post("/chat")
async def chat(request: ChatRequest):
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    try:
        chat_session = model.start_chat(history=request.history)
        response = chat_session.send_message(request.message)
        return {"reply": response.text}
        
    except ResourceExhausted:
        await asyncio.sleep(2)
        try:
            chat_session = model.start_chat(history=request.history)
            response = chat_session.send_message(request.message)
            return {"reply": response.text}
        except ResourceExhausted:
            return {"reply": "I'm a bit busy right now — try again in a moment!"}
        except PermissionDenied as e:
            return {"reply": f"API error: {str(e)}"}
        except GoogleAPIError as e:
            return {"reply": f"API error: {str(e)}"}
        except Exception as e:
            print(traceback.format_exc())
            return {"reply": "Something went wrong — please retry."}
            
    except PermissionDenied as e:
        return {"reply": f"API error: {str(e)}"}
    except GoogleAPIError as e:
        return {"reply": f"API error: {str(e)}"}
    except Exception as e:
        print(traceback.format_exc())
        return {"reply": "Something went wrong — please retry."}

@app.post("/vision")
async def vision(image: UploadFile = File(...), prompt: str = Form("Analyze this image related to movies or anime.")):
    try:
        contents = await image.read()
        image_part = {
            "mime_type": image.content_type,
            "data": contents
        }
        
        vision_prompt = f"First verify if this image is movies/anime-related (poster, screenshot, manga panel, cosplay, Blu-ray cover, fan art). If it is not related, politely decline and redirect the user. If it is related, answer this prompt: {prompt}"
        
        response = model.generate_content([image_part, vision_prompt])
        return {"reply": response.text}
        
    except ResourceExhausted:
        await asyncio.sleep(2)
        try:
            response = model.generate_content([image_part, vision_prompt])
            return {"reply": response.text}
        except ResourceExhausted:
            return {"reply": "I'm a bit busy right now — try again in a moment!"}
        except PermissionDenied as e:
            return {"reply": f"API error: {str(e)}"}
        except GoogleAPIError as e:
            return {"reply": f"API error: {str(e)}"}
        except Exception as e:
            print(traceback.format_exc())
            return {"reply": "Something went wrong — please retry."}
            
    except PermissionDenied as e:
        return {"reply": f"API error: {str(e)}"}
    except GoogleAPIError as e:
        return {"reply": f"API error: {str(e)}"}
    except Exception as e:
        print(traceback.format_exc())
        return {"reply": "Something went wrong — please retry."}
