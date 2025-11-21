from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List

class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    completed: bool = False
    priority: Optional[str] = "medium"
    due_date: Optional[datetime] = None

class TaskCreate(TaskBase):
    original_text: Optional[str] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[str] = None
    due_date: Optional[datetime] = None

class TaskResponse(TaskBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    original_text: Optional[str] = None
    audio_file_path: Optional[str] = None
    
    class Config:
        from_attributes = True

class TextExtractionRequest(BaseModel):
    text: str = Field(..., min_length=1)

class ExtractedTasksResponse(BaseModel):
    tasks: List[TaskCreate]
    raw_response: Optional[str] = None