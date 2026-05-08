from docling.document_converter import DocumentConverter
import os

#docling is a powerful library for converting various document formats into structured data.
# In this example, we will use it to convert a MaRisk PDF document into Markdown format,
# which is ideal for Retrieval-Augmented Generation (RAG) applications.

# Get the absolute path to the project root
# Script is in src/ingestion/, so root is two levels up
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, "..", ".."))

# Path to your MaRisk PDF
source = os.path.join(project_root, "Data", "Bafin", "dl_rs_06_2024_MaRisk_pdf_BA.pdf")

print(f"DEBUG: Current Working Directory: {os.getcwd()}")
print(f"DEBUG: Project Root identified as: {project_root}")
print(f"DEBUG: Looking for file at: {source}")

if not os.path.exists(source):
    print(f"Error: File not found at {source}")
    # List files in the Bafin folder for debugging
    bafin_dir = os.path.join(project_root, "Data", "Bafin")
    if os.path.exists(bafin_dir):
        print(f"Files found in {bafin_dir}: {os.listdir(bafin_dir)}")
    else:
        print(f"Directory not found: {bafin_dir}")
else:
    # Initialize the converter
    print("File found! Initializing converter...")
    converter = DocumentConverter()

    # Convert the PDF into a Docling object
    result = converter.convert(source)

    # Export the entire document to Markdown (best for RAG!)
    content_md = result.document.export_to_markdown()

    print("\n--- Document Preview (First 500 chars) ---")
    print(content_md[:500]) 