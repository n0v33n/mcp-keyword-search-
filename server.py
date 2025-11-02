import logging
import os
from pathlib import Path
from typing import Optional
from fastmcp import FastMCP

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler()]
)

logger = logging.getLogger("file-search-mcp-server")

# Initialize FastMCP server
mcp = FastMCP(name="file-search-server")

@mcp.tool()
def search_keyword_in_file(filepath: str, keyword: str) -> dict:
    """
    Search for a keyword within a specified file.
    
    Args:
        filepath: Path to the file to search
        keyword: Keyword to search for in the file
        
    Returns:
        Dictionary containing search results with line numbers and matching lines
    """
    logger.info(f"Searching for '{keyword}' in {filepath}")
    
    try:
        # Check if file exists
        if not os.path.exists(filepath):
            return {
                "success": False,
                "error": f"File not found: {filepath}",
                "matches": []
            }
        
        # Read file and search for keyword
        matches = []
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as file:
            for line_num, line in enumerate(file, 1):
                if keyword.lower() in line.lower():
                    matches.append({
                        "line_number": line_num,
                        "content": line.strip()
                    })
        
        return {
            "success": True,
            "filepath": filepath,
            "keyword": keyword,
            "total_matches": len(matches),
            "matches": matches
        }
        
    except Exception as e:
        logger.error(f"Error searching file: {str(e)}")
        return {
            "success": False,
            "error": str(e),
            "matches": []
        }

@mcp.tool()
def search_keyword_in_directory(directory: str, keyword: str, file_extension: str = "*") -> dict:
    """
    Search for a keyword in all files within a directory.
    
    Args:
        directory: Path to the directory to search
        keyword: Keyword to search for
        file_extension: File extension filter (e.g., 'txt', 'py', '*' for all)
        
    Returns:
        Dictionary containing search results across all matching files
    """
    logger.info(f"Searching for '{keyword}' in directory {directory}")
    
    try:
        if not os.path.exists(directory):
            return {
                "success": False,
                "error": f"Directory not found: {directory}",
                "results": []
            }
        
        results = []
        pattern = f"*.{file_extension}" if file_extension != "*" else "*"
        
        for filepath in Path(directory).rglob(pattern):
            if filepath.is_file():
                file_results = search_keyword_in_file(str(filepath), keyword)
                if file_results["success"] and file_results["total_matches"] > 0:
                    results.append(file_results)
        
        return {
            "success": True,
            "directory": directory,
            "keyword": keyword,
            "files_searched": len(list(Path(directory).rglob(pattern))),
            "files_with_matches": len(results),
            "results": results
        }
        
    except Exception as e:
        logger.error(f"Error searching directory: {str(e)}")
        return {
            "success": False,
            "error": str(e),
            "results": []
        }

if __name__ == "__main__":
    logger.info("Starting File Search MCP Server...")
    try:
        mcp.run(transport="stdio")
    except Exception as e:
        logger.error(f"Server error: {str(e)}")
    finally:
        logger.info("Server terminated")
