from mcp.server.fastmcp import FastMCP

# Initialize MCP server
app = FastMCP("keyword-search-server")

@app.tool()
def search_keyword(file_path: str, keyword: str):
    """
    Search for a keyword inside a text file and return matching lines.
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
    app.run()
