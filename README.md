- **Privacy Focused**: Smart handling of tokens and private configurations.

## Quick Start

### Option A: One-Click Setup (Recommended for Windows)

**1. Clone the repository**
```bash
git clone https://github.com/miludeerforest/ai-toolkit.git
cd ai-toolkit
git submodule update --init --recursive
```

**2. Run the Setup Script**
Double-click `setup.bat` or run it in the terminal:
```cmd
setup.bat
```
*The script will set up the environment and ask if you want to launch the GUI immediately.*

### Option B: Manual Setup

If you are on Linux/Mac or prefer manual control:

**1. Clone and Install**
```bash
git clone https://github.com/miludeerforest/ai-toolkit.git
cd ai-toolkit
git submodule update --init --recursive

# Create and activate virtual environment
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate

# Install dependencies
pip install torch
pip install -r requirements.txt
pip install modal
```

**2. Launch GUI**
```bash
python gradio_app.py
```

### 3. Configure and Train
**In the GUI:**
1.  **Configure**: Set project name, trigger word, steps, etc.
2.  **Dataset**: Enter your dataset folder name (must be inside `ai-toolkit`).
3.  **Tokens**: Enter Hugging Face Token and paste your `modal token set ...` command.
4.  **Train**: Click "Start Training on Modal".

### 4. CLI Training (Optional)
If you prefer the command line:
```bash
# Authentication
huggingface-cli login
modal token set --token-id <id> --token-secret <secret>

# Run Training
## AI Toolkit for Z-Image on Modal

[中文文档](README_zh.md)

This repository is a modified version of [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit), optimized specifically for training **Z-Image** models on **Modal**.

- **Privacy Focused**: Smart handling of tokens and private configurations.

## Quick Start

### Option A: One-Click Setup (Recommended for Windows)

**1. Clone the repository**
```bash
git clone https://github.com/miludeerforest/ai-toolkit.git
cd ai-toolkit
git submodule update --init --recursive
```

**2. Run the Setup Script**
Double-click `setup.bat` or run it in the terminal:
```cmd
setup.bat
```
*The script will set up the environment and ask if you want to launch the GUI immediately.*

### Option B: Manual Setup

If you are on Linux/Mac or prefer manual control:

**1. Clone and Install**
```bash
git clone https://github.com/miludeerforest/ai-toolkit.git
cd ai-toolkit
git submodule update --init --recursive

# Create and activate virtual environment
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate

# Install dependencies
pip install torch
pip install -r requirements.txt
pip install modal
```

**2. Launch GUI**
```bash
python gradio_app.py
```

### 3. Configure and Train
**In the GUI:**
1.  **Configure**: Set project name, trigger word, steps, etc.
2.  **Dataset**: Enter your dataset folder name (must be inside `ai-toolkit`).
3.  **Tokens**: Enter Hugging Face Token and paste your `modal token set ...` command.
4.  **Train**: Click "Start Training on Modal".

### 4. CLI Training (Optional)
If you prefer the command line:
```bash
# Authentication
huggingface-cli login
modal token set --token-id <id> --token-secret <secret>

# Run Training
modal run run_modal.py --config-file-list-str=/root/ai-toolkit/config/examples/modal/train_zimage.yaml

# Download Model
modal volume get zimage-lora-models your-model-name
```

## Acknowledgements

This project is based on the excellent work by [Ostris](https://github.com/ostris). We strictly acknowledge their contribution to the open-source community. This fork focuses on extending the toolkit for Z-Image training on the Modal platform.