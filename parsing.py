import os
from pathlib import Path
from docling.document_converter import DocumentConverter
from tqdm import tqdm

# --- Configuration ---
INPUT_DIR = Path("supreme_court_judgments")
OUTPUT_DIR = Path("parsed_judgments")
OUTPUT_DIR.mkdir(exist_ok=True)

def batch_convert():
    converter = DocumentConverter()
    
    # Use rglob to find all PDFs recursively in all subfolders
    #all_pdfs = list(INPUT_DIR.rglob("*.pdf"))
    #print(f"Found {len(all_pdfs)} documents. Starting conversion...")

    all_pdfs = [p for p in INPUT_DIR.rglob("*") if p.suffix.lower() == ".pdf"]
    
    print(f"--- Legal Doc Analysis Pipeline ---")
    print(f"Total PDFs found: {len(all_pdfs)}")
    
    
    # For testing, let's just do the first 5
    for pdf_path in tqdm(all_pdfs[:], desc="Converting"):
        try:
            # 1. Convert PDF to structured document object
            result = converter.convert(pdf_path)
            
            # 2. Export to Markdown
            md_content = result.document.export_to_markdown()
            
            # 3. Save with same filename but .md extension
            relative_path = pdf_path.relative_to(INPUT_DIR)
            target_file = OUTPUT_DIR / relative_path.with_suffix(".md")
            
            # Create subfolders in output if they don't exist
            target_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(target_file, "w", encoding="utf-8") as f:
                f.write(md_content)
                
        except Exception as e:
            print(f"Error processing {pdf_path.name}: {e}")

if __name__ == "__main__":
    batch_convert()