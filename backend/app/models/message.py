from pydantic import BaseModel, Field


class MessageRequest(BaseModel):
    customer_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=1000)


class MessageResponse(BaseModel):
    customer_id: str
    response: str
    status: str