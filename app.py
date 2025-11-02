import gradio as gr
import json
import os
from pathlib import Path

def search_keyword_in_file(filepath: str, keyword: str) -> dict:
    """Search for a keyword within a specified file."""
    try:
        if not os.path.exists(filepath):
            return {
                "success": False,
                "error": f"File not found: {filepath}",
                "matches": []
            }
        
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
        return {
            "success": False,
            "error": str(e),
            "matches": []
        }

def search_interface(filepath, keyword):
    """Gradio interface wrapper"""
    result = search_keyword_in_file(filepath, keyword)
    return json.dumps(result, indent=2)

def upload_and_search(file, keyword):
    """Search in uploaded file"""
    if file is None:
        return json.dumps({"error": "No file uploaded"}, indent=2)
    
    result = search_keyword_in_file(file.name, keyword)
    return json.dumps(result, indent=2)

# Create Gradio interface with tabs
with gr.Blocks(title="MCP File Search Server") as demo:
    gr.Markdown("# 🔍 MCP File Search Server")
    gr.Markdown("Search for keywords in files using Model Context Protocol")
    
    with gr.Tab("Search File Path"):
        with gr.Row():
            filepath_input = gr.Textbox(
                label="File Path",
                placeholder="/path/to/file.txt",
                value="test_files/sample.txt"
            )
            keyword_input1 = gr.Textbox(
                label="Keyword to Search",
                placeholder="Enter keyword"
            )
        
        search_btn1 = gr.Button("🔎 Search", variant="primary")
        output1 = gr.JSON(label="Search Results")
        
        search_btn1.click(
            fn=search_interface,
            inputs=[filepath_input, keyword_input1],
            outputs=output1
        )
    
    with gr.Tab("Upload & Search"):
        with gr.Row():
            file_upload = gr.File(label="Upload File", file_types=[".txt", ".py", ".md", ".json", ".csv"])
            keyword_input2 = gr.Textbox(
                label="Keyword to Search",
                placeholder="Enter keyword"
            )
        
        search_btn2 = gr.Button("🔎 Search", variant="primary")
        output2 = gr.JSON(label="Search Results")
        
        search_btn2.click(
            fn=upload_and_search,
            inputs=[file_upload, keyword_input2],
            outputs=output2
        )
    
    with gr.Tab("MCP Server Info"):
        gr.Markdown("""
        ## MCP Server Details
        
        **Server Name:** file-search-server
        
        **Available Tools:**
        - `search_keyword_in_file`: Search for keywords in a specific file
        
        **Usage with MCP Inspector:**
        ```
        {
          "filepath": "test_files/sample.txt",
          "keyword": "Python"
        }
        ```
        
        **GitHub Repository:** [Your Repository Link]
        """)

# Launch with MCP support
if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        mcp_server=True
    )
