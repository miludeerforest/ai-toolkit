# Modal 上的 Z-Image AI Toolkit

本仓库是 [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit) 的修改版，专门针对在 **Modal** 平台上训练 **Z-Image** 模型进行了优化。

它包含了自定义的 Gradio 前端界面、自动化安装脚本以及为 Z-Image 训练量身定制的配置文件。

## 功能特性

- **Z-Image 支持**：预配置了 Z-Image 训练所需的所有依赖项和适配器设置。
- **Modal 集成**：无缝在 Modal 的 GPU 基础设施上运行训练任务。
- **Gradio 图形界面**：用户友好的 Web 界面，用于配置参数、管理 Token 和启动训练。
- **自动化安装**：提供 `setup.bat` 脚本，Windows 环境下一键配置。
- **隐私保护**：智能处理 Token 和私有配置文件，防止泄露。

## 快速开始

### 选项 A: 一键安装 (推荐 Windows 用户)

**1. 克隆仓库**
```bash
git clone https://github.com/miludeerforest/ai-toolkit.git
cd ai-toolkit
git submodule update --init --recursive
```

**2. 运行安装脚本**
双击 `setup.bat` 或在终端中运行：
```cmd
setup.bat
```
*脚本将自动设置环境，并在完成后询问您是否立即启动图形界面。*

### 选项 B: 手动安装

如果您使用的是 Linux/Mac 或喜欢手动控制：

**1. 克隆并安装**
```bash
git clone https://github.com/miludeerforest/ai-toolkit.git
cd ai-toolkit
git submodule update --init --recursive

# 创建并激活虚拟环境
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate

# 安装依赖
pip install torch
pip install -r requirements.txt
pip install modal
```

**2. 启动图形界面**
```bash
python gradio_app.py
```

### 3. 配置与训练
**在图形界面中：**
1.  **配置参数**：设置项目名称、触发词、训练步数等。
2.  **数据集**：输入您的数据集文件夹名称（必须在 `ai-toolkit` 文件夹内）。
3.  **Token 设置**：输入 Hugging Face Token 并粘贴您的 `modal token set ...` 完整命令。
4.  **开始训练**：点击“在 Modal 上开始训练”按钮。

### 4. 命令行训练 (可选)
如果您更喜欢使用命令行：
```bash
# 认证
huggingface-cli login
modal token set --token-id <id> --token-secret <secret>

# 运行训练
modal run run_modal.py --config-file-list-str=/root/ai-toolkit/config/examples/modal/train_zimage.yaml

# 下载模型
modal volume get zimage-lora-models your-model-name
```

## 致谢

本项目基于 [Ostris](https://github.com/ostris) 的杰出工作。我们在此诚挚感谢他对开源社区的贡献。本分支专注于扩展该工具包以支持在 Modal 平台上进行 Z-Image 训练。
