# AI Toolkit for Z-Image on Modal

This repository is a modified version of [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit), optimized specifically for training **Z-Image** models on **Modal**.

It includes a custom Gradio frontend, automated setup scripts, and configurations tailored for Z-Image training.

## Features

- **Z-Image Support**: Pre-configured for Z-Image training with necessary dependencies and adapter settings.
- **Modal Integration**: Seamlessly runs training jobs on Modal's GPU infrastructure.
- **Gradio GUI**: A user-friendly web interface to configure parameters, manage tokens, and launch training.
- **Automated Setup**: One-click `setup.bat` for Windows environment configuration.
- **Privacy Focused**: Smart handling of tokens and private configurations.

## Quick Start

### 1. Setup

**Step 1: Clone the repository**
```bash
git clone https://github.com/miludeerforest/ai-toolkit.git
cd ai-toolkit
git submodule update --init --recursive
```

**Step 2: Run the Setup Script**
Double-click `setup.bat` or run:
```cmd
setup.bat
```

### 2. Configure and Train (GUI)

Launch the configuration tool:
```bash
python gradio_app.py
```

**In the GUI:**
1.  **Configure**: Set project name, trigger word, steps, etc.
2.  **Dataset**: Enter your dataset folder name (must be inside `ai-toolkit`).
3.  **Tokens**: Enter Hugging Face Token and paste your `modal token set ...` command.
4.  **Train**: Click "Start Training on Modal".

### 3. Manual Training (CLI)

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