#!/usr/bin/env python3
"""
下载Qwen模型 从huggingface 并且在本地存放
"""

from huggingface_hub import snapshot_download
from pathlib import Path

# ==============================
# Configuration
# ==============================

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"
LOCAL_DATA_DIR = Path("/home/fredkeira/Data")
LOCAL_MODEL_DIR = LOCAL_DATA_DIR/"Qwen/Qwen2.5-0.5B-Instruct"

# ==============================
# Download
# ==============================

def main():
    LOCAL_MODEL_DIR.mkdir(parents=True, exist_ok=True)

    snapshot_download(
        repo_id=MODEL_ID,
        local_dir=str(LOCAL_MODEL_DIR),
        local_dir_use_symlinks=False
    )

    print("===================================")
    print("Qwen model downloaded successfully")
    print(f"Model ID : {MODEL_ID}")
    print(f"Saved to : {LOCAL_MODEL_DIR.resolve()}")
    print("===================================")


if __name__ == "__main__":
    main()
