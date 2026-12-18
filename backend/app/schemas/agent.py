from pydantic import BaseModel

class RequestClassification(BaseModel):

    intent : str
    domain : str
    requires_data:bool
    reasoning : str