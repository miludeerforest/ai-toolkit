import gradio as gr
import yaml
import os
import subprocess
from dotenv import load_dotenv
import pathlib
import shutil

# Load environment variables
load_dotenv()

# Configuration Paths
CONFIG_EXAMPLE_PATH = os.path.join("config", "examples", "modal", "train_zimage_example.yaml")
CONFIG_USER_PATH = os.path.join("config", "examples", "modal", "train_zimage.yaml")
ENV_PATH = ".env"

# Ensure User Config Exists
if not os.path.exists(CONFIG_USER_PATH):
    if os.path.exists(CONFIG_EXAMPLE_PATH):
        print(f"User config not found. Creating {CONFIG_USER_PATH} from example.")
        shutil.copy(CONFIG_EXAMPLE_PATH, CONFIG_USER_PATH)
    else:
        print(f"Warning: Example config {CONFIG_EXAMPLE_PATH} not found!")

# Use USER config for all operations
CONFIG_PATH = CONFIG_USER_PATH

def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return config

def save_config_to_file(config):
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        yaml.dump(config, f, sort_keys=False, allow_unicode=True)

def get_config_values():
    config = load_config()
    process = config["config"]["process"][0]
    
    name = config["config"]["name"]
    trigger_word = process["trigger_word"]
    steps = process["train"]["steps"]
    lr = process["train"]["lr"]
    
    # Dataset (assuming first one)
    dataset = process["datasets"][0]
    folder_path = dataset["folder_path"]
    # Convert remote path to local folder name for display if possible
    # /root/ai-toolkit/dataset_name -> dataset_name
    # We display the raw value from config, or try to make it user friendly?
    # Let's display the relative path if it starts with /root/ai-toolkit/
    if folder_path.startswith("/root/ai-toolkit/"):
        local_folder = folder_path.replace("/root/ai-toolkit/", "")
    else:
        local_folder = folder_path

    prompts = process["sample"]["prompts"]
    prompts_str = "\n".join(prompts)
    
    return name, trigger_word, steps, lr, local_folder, prompts_str

def normalize_dataset_path(input_path):
    """
    Smartly handle dataset path:
    1. If absolute path inside current working directory (ai-toolkit), convert to relative.
    2. If relative path, assume it's inside ai-toolkit.
    3. Return the remote path format: /root/ai-toolkit/relative/path
    """
    cwd = os.getcwd()
    input_path = input_path.strip().strip('"').strip("'") # Remove quotes if user added them
    
    # Check if it's an absolute path
    if os.path.isabs(input_path):
        # Check if it is inside the current working directory
        try:
            # commonpath will throw error if drives are different on Windows
            if os.path.commonpath([cwd, input_path]) == cwd:
                rel_path = os.path.relpath(input_path, cwd)
            else:
                # Outside of ai-toolkit
                return None, "错误：数据集路径必须在 ai-toolkit 目录下（因为 Modal 挂载限制）。"
        except ValueError:
             return None, "错误：数据集路径必须在 ai-toolkit 目录下（因为 Modal 挂载限制）。"
    else:
        # Assume relative path
        rel_path = input_path

    # Normalize slashes to forward slashes for Linux/Modal
    rel_path = rel_path.replace("\\", "/")
    
    # Remove leading ./ if present
    if rel_path.startswith("./"):
        rel_path = rel_path[2:]
        
    remote_path = f"/root/ai-toolkit/{rel_path}"
    return remote_path, None

def save_changes(name, trigger_word, steps, lr, dataset_path_input, prompts_str):
    config = load_config()
    process = config["config"]["process"][0]
    
    config["config"]["name"] = name
    process["trigger_word"] = trigger_word
    process["train"]["steps"] = int(steps)
    process["train"]["lr"] = float(lr)
    
    # Update dataset path with smart logic
    remote_path, error = normalize_dataset_path(dataset_path_input)
    if error:
        return error
        
    process["datasets"][0]["folder_path"] = remote_path
    
    # Update prompts
    prompts_list = [p.strip() for p in prompts_str.split("\n") if p.strip()]
    process["sample"]["prompts"] = prompts_list
    
    save_config_to_file(config)
    return f"配置已保存！数据集路径已设置为: {remote_path}"

import re

def update_tokens(hf_token, modal_command):
    messages = []
    
    # Parse Modal Command if provided
    modal_token_id = None
    modal_token_secret = None
    
    if modal_command:
        # Try to extract tokens from command like: modal token set --token-id <id> --token-secret <secret>
        # or modal token set --token-id=<id> --token-secret=<secret>
        id_match = re.search(r"--token-id[=\s]+([^\s]+)", modal_command)
        secret_match = re.search(r"--token-secret[=\s]+([^\s]+)", modal_command)
        
        if id_match and secret_match:
            modal_token_id = id_match.group(1)
            modal_token_secret = secret_match.group(1)
        else:
            messages.append("警告：无法从 Modal 命令中解析出 Token ID 和 Secret，将直接尝试运行该命令。")

    # 1. Save to .env
    env_vars = {}
    if os.path.exists(ENV_PATH):
        with open(ENV_PATH, "r") as f:
            for line in f:
                if "=" in line:
                    k, v = line.strip().split("=", 1)
                    env_vars[k] = v
    
    if hf_token:
        env_vars["HF_TOKEN"] = hf_token
    if modal_token_id:
        env_vars["MODAL_TOKEN_ID"] = modal_token_id
    if modal_token_secret:
        env_vars["MODAL_TOKEN_SECRET"] = modal_token_secret
        
    with open(ENV_PATH, "w") as f:
        for k, v in env_vars.items():
            f.write(f"{k}={v}\n")
    
    os.environ.update(env_vars)
    messages.append("环境变量 (.env) 已更新。")

    # 2. Run huggingface-cli login
    if hf_token:
        try:
            subprocess.run(["huggingface-cli", "login", "--token", hf_token], check=True, capture_output=True)
            messages.append("Hugging Face 登录成功。")
        except subprocess.CalledProcessError as e:
            messages.append(f"Hugging Face 登录失败: {e.stderr.decode() if e.stderr else str(e)}")
        except FileNotFoundError:
             messages.append("未找到 huggingface-cli 命令。")

    # 3. Run modal token set
    if modal_command:
        try:
            # Execute the command string directly
            # We use shell=True because the user might paste a full command string
            subprocess.run(modal_command, shell=True, check=True, capture_output=True)
            messages.append("Modal Token 设置成功 (命令已执行)。")
        except subprocess.CalledProcessError as e:
            messages.append(f"Modal 设置失败: {e.stderr.decode() if e.stderr else str(e)}")
            
    return "\n".join(messages)

# ... (run_training function remains same)

with gr.Blocks(title="AI Toolkit - Z-Image 训练器") as demo:
    gr.Markdown("# AI Toolkit - Z-Image 训练配置工具")
    
    with gr.Tab("参数配置"):
        with gr.Row():
            name_input = gr.Textbox(label="项目名称 (Project Name)")
            trigger_word_input = gr.Textbox(label="触发词 (Trigger Word)")
        
        with gr.Row():
            steps_input = gr.Number(label="训练步数 (Steps)", precision=0)
            lr_input = gr.Number(label="学习率 (Learning Rate)")
            
        dataset_input = gr.Textbox(label="数据集路径 (Dataset Path)", 
                                 info="支持相对路径（如 'linyaru_v2'）或 ai-toolkit 目录下的绝对路径（如 'D:\\ai-toolkit\\linyaru_v2'）")
        
        prompts_input = gr.TextArea(label="采样提示词 (Sample Prompts) - 每行一个", lines=5)
        
        refresh_btn = gr.Button("刷新配置")
        save_btn = gr.Button("保存配置", variant="primary")
        config_status = gr.Textbox(label="状态", interactive=False)

    with gr.Tab("环境与 Token 设置"):
        gr.Markdown("在此设置 API Token。")
        hf_token_input = gr.Textbox(label="Hugging Face Token", type="password")
        
        modal_command_input = gr.Textbox(
            label="Modal Setup Command", 
            info="请粘贴完整的 Modal 设置命令，例如: modal token set --token-id ... --token-secret ...",
            lines=2
        )
        
        save_tokens_btn = gr.Button("执行并保存")
        token_status = gr.Textbox(label="状态", interactive=False)

    with gr.Tab("运行训练"):
        gr.Markdown("## 准备好开始了吗？")
        run_btn = gr.Button("在 Modal 上开始训练", variant="primary")
        run_output = gr.Textbox(label="输出结果", interactive=False)

    # Event Handlers
    refresh_btn.click(
        get_config_values, 
        outputs=[name_input, trigger_word_input, steps_input, lr_input, dataset_input, prompts_input]
    )
    
    save_btn.click(
        save_changes,
        inputs=[name_input, trigger_word_input, steps_input, lr_input, dataset_input, prompts_input],
        outputs=config_status
    )
    
    save_tokens_btn.click(
        update_tokens,
        inputs=[hf_token_input, modal_command_input],
        outputs=token_status
    )
    
    run_btn.click(
        run_training,
        outputs=run_output
    )
    
    # Load on start
    demo.load(
        get_config_values, 
        outputs=[name_input, trigger_word_input, steps_input, lr_input, dataset_input, prompts_input]
    )

if __name__ == "__main__":
    demo.launch()
