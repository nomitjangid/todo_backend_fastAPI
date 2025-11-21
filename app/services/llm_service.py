from openai import OpenAI
import os
import json
from typing import List, Dict

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
)

async def extract_tasks_from_text(text: str) -> List[Dict]:
    """Extract tasks from text using OpenAI"""
    
    prompt = f"""
    Extract all tasks from the following text. For each task, identify:
    - title (required): A clear, concise task title
    - description (optional): Additional details about the task
    - priority (optional): low, medium, or high
    - due_date (optional): In ISO format if mentioned
    
    Return the tasks as a JSON array. Example format:
    [
        {{
            "title": "Complete project report",
            "description": "Finish the Q4 report with all metrics",
            "priority": "high",
            "completed": false
        }}
    ]
    
    Text to analyze:
    {text}
    
    Return only the JSON array, no additional text.
    """
    
    try:
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
            messages=[
                {"role": "system", "content": "You are a helpful assistant that extracts tasks from text and returns them in JSON format."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        
        content = response.choices[0].message.content.strip()
        
        # Remove markdown code blocks if present
        if content.startswith(""):
            content = content.split("")[1]
            if content.startswith("json"):
                content = content[4:]
            content = content.strip()
        
        tasks = json.loads(content)
        return tasks
    except Exception as e:
        print(f"Error extracting tasks: {e}")
        return []
        raise Exception(f"LLM extraction failed: {str(e)}")