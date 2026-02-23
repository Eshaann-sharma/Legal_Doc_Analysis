import os
import time
import torch
import pdfplumber
from tqdm import tqdm
from transformers import AutoTokenizer, AutoModel

# --- 1. Configuration (Local & Mac Optimized) ---
DATA_ROOT = "supreme_court_judgments"
MODEL_PATH = "./models/InLegalBERT" 

# Check for Apple Silicon GPU (MPS), otherwise fallback to CPU
if torch.backends.mps.is_available():
    DEVICE = torch.device("mps")
    print("Using Device: Apple Silicon GPU (MPS)")
else:
    DEVICE = torch.device("cpu")
    print("Using Device: CPU")

# --- 2. Load InLegalBERT Locally ---
print(f"Loading model from {MODEL_PATH}...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModel.from_pretrained(MODEL_PATH).to(DEVICE)
model.eval()

# --- 3. Benchmark Logic ---
def run_local_benchmark(limit_per_year=2):
    results = []
    # Find all year folders
    years = sorted([d for d in os.listdir(DATA_ROOT) if os.path.isdir(os.path.join(DATA_ROOT, d))])
    
    for year in tqdm(years, desc="Processing Years"):
        year_path = os.path.join(DATA_ROOT, year)
        pdf_files = [f for f in os.listdir(year_path) if f.endswith(".pdf")][:limit_per_year]
        
        for pdf_name in pdf_files:
            pdf_path = os.path.join(year_path, pdf_name)
            
            try:
                # Text Extraction
                with pdfplumber.open(pdf_path) as pdf:
                    text = pdf.pages[0].extract_text() or ""
                
                # Inference Timing
                start_time = time.time()
                inputs = tokenizer(text[:2000], return_tensors="pt", truncation=True, max_length=512).to(DEVICE)
                
                with torch.no_grad():
                    _ = model(**inputs)
                
                latency = time.time() - start_time
                results.append(latency)
            except Exception as e:
                continue
                
    return results

if __name__ == "__main__":
    latencies = run_local_benchmark()
    if latencies:
        avg_latency = sum(latencies) / len(latencies)
        print(f"\n--- Local Benchmark Summary ---")
        print(f"Average Inference Speed: {avg_latency:.4f} seconds per document")
        print(f"Total Documents Tested: {len(latencies)}")
        print(f"Theoretical throughput: {1/avg_latency:.2f} docs/sec")