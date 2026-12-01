from pydantic import BaseModel

class HelpRequestBodyAI(BaseModel):
  subject:str
  prompt:str

class RequestBodyAI(BaseModel):
  prompt:str
  
class ResponseBodyAI(BaseModel):
  response:str