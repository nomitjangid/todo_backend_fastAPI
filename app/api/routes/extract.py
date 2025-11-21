from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Task
from app.schemas import TaskResponse
from app.services.llm_service import extract_tasks_from_text
import os

router = APIRouter(prefix="/extract", tags=["extract"])

@router.post("/text", response_model=List[TaskResponse])
async def extract_from_text(
    text: str,
    db: Session = Depends(get_db)
):
    """Extract tasks from plain text using LLM"""
    try:
        tasks_data = await extract_tasks_from_text(text)
        
        created_tasks = []
        for task_data in tasks_data:
            db_task = Task(**task_data)
            db.add(db_task)
            db.commit()
            db.refresh(db_task)
            created_tasks.append(db_task)
        
        return created_tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error extracting tasks: {str(e)}")

@router.post("/file", response_model=List[TaskResponse])
async def extract_from_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Extract tasks from uploaded file"""
    try:
        content = await file.read()
        text = content.decode('utf-8')
        
        tasks_data = await extract_tasks_from_text(text)
        
        created_tasks = []
        for task_data in tasks_data:
            db_task = Task(**task_data)
            db.add(db_task)
            db.commit()
            db.refresh(db_task)
            created_tasks.append(db_task)
        
        return created_tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")