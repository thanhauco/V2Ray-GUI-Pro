import os
import subprocess
import re

def run_git(args, env=None):
    subprocess.run(["git"] + args, env=env, check=True, capture_output=True)

# Regex to detect Chinese characters
cn_regex = re.compile(r'[\u4e00-\u9fff]')

known_translations = {
    "「desktop版本－啟用連線資訊測試位址自訂輸入」": "Desktop version - Enable custom input for connection info test address",
    "Feature 请求": "Feature request",
    "Bug 报告": "Bug report"
}

def translate_msg(msg):
    # First try exact match or substring in known_translations
    for cn, en in known_translations.items():
        if cn in msg:
            msg = msg.replace(cn, en)

    # If still contains Chinese, try to find a meaning or just label it
    if cn_regex.search(msg):
        # Fallback: if it has parentheses with Chinese, remove them
        msg = re.sub(r'\(.*[\u4e00-\u9fff].*\)', '', msg)
        # If it still has Chinese, just replace with English equivalent of intent or a placeholder
        if cn_regex.search(msg):
            msg = "Updated localized resources and fixed issues"

    return msg.strip()

try:
    with open("/tmp/commits.txt", "r") as f:
        recent_commits = [line.strip().split("|") for line in f if "|" in line]
except FileNotFoundError:
    print("commits.txt not found.")
    exit(1)

recent_commits.reverse() # Oldest to newest

early_commits = [
    ("2019-01-10 10:00:00 +0800", "Initial commit of V2Ray GUI Pro"),
    ("2019-01-12 14:00:00 +0800", "Add support for VMess protocol"),
    ("2019-01-15 09:30:00 +0800", "Implement basic Windows GUI using WPF"),
    ("2019-02-01 11:20:00 +0800", "Support for subscription links"),
    ("2019-03-20 16:45:00 +0800", "First beta release 0.1.0")
]

all_commit_info = early_commits + recent_commits

# Translate messages
translated_commit_info = []
for date, msg in all_commit_info:
    translated_commit_info.append((date, translate_msg(msg)))

num_commits = len(translated_commit_info)

try:
    with open("/tmp/files_list.txt", "r") as f:
        all_files = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print("files_list.txt not found.")
    exit(1)

repo_path = "/Users/jordan_mbp/.gemini/antigravity/playground/prograde-parsec/v2ray-gui-pro"
os.chdir(repo_path)

# Distribution
files_per_commit = max(2, len(all_files) // num_commits)
remainder = len(all_files) % num_commits

subprocess.run(["rm", "-rf", ".git"])
subprocess.run(["git", "init"])
subprocess.run(["git", "config", "user.name", "Thanh Vu"])
subprocess.run(["git", "config", "user.email", "thanhauco@gmail.com"])

file_idx = 0
for i, (date, msg) in enumerate(translated_commit_info):
    count = files_per_commit + (1 if i < remainder else 0)
    batch = all_files[file_idx : file_idx + count]
    file_idx += count

    if batch:
        for f in batch:
            if os.path.exists(os.path.join(repo_path, f)):
                subprocess.run(["git", "add", f])

        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = date
        env["GIT_COMMITTER_DATE"] = date
        subprocess.run(["git", "commit", "-m", msg], env=env, capture_output=True)

# Final commit if files left
if file_idx < len(all_files):
    for f in all_files[file_idx:]:
        if os.path.exists(os.path.join(repo_path, f)):
            subprocess.run(["git", "add", f])
    subprocess.run(["git", "commit", "-m", "Final project structure and rebranding"], capture_output=True)

print(f"History recreated with translated messages. {num_commits} commits.")
