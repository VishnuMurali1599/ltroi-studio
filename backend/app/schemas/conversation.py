from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ConversationCreate(BaseModel):
    title : str
    
class ConversationResponse(BaseModel):

    id : int
    title : str
    created_at : datetime
    updated_at : datetime
    model_config =  ConfigDict(from_attributes =True)

class MessageCreate(BaseModel):

    content : str
    role : str

class MessageResponse(BaseModel):

    id : int
    conversation_id : int
    content : str
    role : str
    created_at : datetime
    model_config = ConfigDict(from_attributes=True)

