import os
from fastapi import FastAPI
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

#from schemas import RequestBodyAI, ResponseBodyAI,HelpRequestBodyAI

# -------------------------------
# Environment Setup
# -------------------------------
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME")

app = FastAPI(title="Agent Executor Setup")

# Configure CORS middleware
# This allows browser-based clients from any origin ("*") to access the API
# WARNING: For production, replace ["*"] with specific origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class HelpRequestBodyAI(BaseModel):
  subject:str
  prompt:str

class RequestBodyAI(BaseModel):
  prompt:str
  
class ResponseBodyAI(BaseModel):
  response:str

#  Initialize Model
llm = ChatGoogleGenerativeAI(    
    model=GEMINI_MODEL_NAME,
    api_key=GEMINI_API_KEY   
)

help_llm = ChatGoogleGenerativeAI(    
    model=GEMINI_MODEL_NAME,
    api_key=GEMINI_API_KEY,
    temperature=0.4, 
)

# API Endpoint
@app.post("/help_ai")
async def help_agent_example1(req:HelpRequestBodyAI):
    prompt = f"You are expert in {req.subject}, please give answer in one sentence, please dont include direct answer the response, {req.prompt}"
    response = help_llm.invoke(prompt)
    print(response)
    return ResponseBodyAI(response= response.content[0]["text"]) # type: ignore
  
# API Endpoint
@app.post("/ask_ai")
async def ask_agent_example1(req:RequestBodyAI)->ResponseBodyAI:    
    prompt = f"You are the best motivating mentor, give me answer in 1 or 2 sentences as per the prompt. {req.prompt}" 
    response = llm.invoke(prompt)
    print(response)
    return ResponseBodyAI(response= response.content[0]["text"]) # type: ignore