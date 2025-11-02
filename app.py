from fastapi import FastAPI, Query
from typing import List, Union
import os

app = FastAPI(title="MCP Keyword Search Server")

@app.get("/")
def root():
    return {"message": "MCP Keyword Search API is running on Hugging Face!"}

@app.get("/search")
def search_keyword(file_path: str = Query(...), keyword: str = Query(...)):
    """
    Search for a keyword in a given file.
    Returns all lines containing the keyword (case-insensitive).
    """
    if not os.path.exists(file_path):
        return {"error": f"File not found: {file_path}"}

    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    keyword_lower = keyword.lower()
    matches = [line.strip() for line in lines if keyword_lower in line.lower()]

    if not matches:
        return {"message": f"No matches found for '{keyword}' in {file_path}"}

    return {"matches": matches}

# For Hugging Face Spaces
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
