import os
from huggingface_hub import snapshot_download

# This will download the model to a local folder instead of the hidden cache
local_dir = "./models/InLegalBERT"
os.makedirs(local_dir, exist_ok=True)

print(f"Downloading InLegalBERT to {local_dir}...")

try:
    snapshot_download(
        repo_id="law-ai/InLegalBERT",
        local_dir=local_dir,
        local_dir_use_symlinks=False,
        resume_download=True  # Important: handles the 37% failure
    )
    print("Download Complete!")
except Exception as e:
    print(f"Download failed again. Error: {e}")
    print("Tip: If this keeps failing, try a mobile hotspot or a VPN.")