from mcp.server.fastmcp import FastMCP
# Initialize MCP app
app = FastMCP("keyword-search-server")

@app.tool()
def search_keyword(file_path: str, keyword: str):
    """
    Search for a keyword in a text file and return matching lines.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return {"error": f"File not found: {file_path}"}

    keyword_lower = keyword.lower()
    matches = [line.strip() for line in lines if keyword_lower in line.lower()]
    if not matches:
        return {"message": f"No matches found for '{keyword}'"}
    return {"matches": matches}


if __name__ == "__main__":
    # Run server on port 7860 (Hugging Face default)
    app.run(host="0.0.0.0", port=7860)
