import gradio as gr
from server import search_keyword_in_file, search_keyword_in_directory
import json

def search_interface(filepath, keyword, search_type="file"):
    if search_type == "file":
        result = search_keyword_in_file(filepath, keyword)
    else:
        result = search_keyword_in_directory(filepath, keyword)
    
    return json.dumps(result, indent=2)

demo = gr.Interface(
    fn=search_interface,
    inputs=[
        gr.Textbox(label="File/Directory Path"),
        gr.Textbox(label="Keyword to Search"),
        gr.Radio(["file", "directory"], label="Search Type", value="file")
    ],
    outputs=gr.Textbox(label="Search Results", lines=10),
    title="MCP File Search Server",
    description="Search for keywords in files or directories"
)

if __name__ == "__main__":
    demo.launch()
