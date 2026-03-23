# dev-productivity-toolkit
A curated developer productivity toolkit featuring scripts, automation tools, and practical resources to streamline workflows. Designed to reduce repetitive tasks, improve efficiency, and support modern development practices. Open-source and continuously evolving.
import json
from datetime import date

CONFIG_FILE = "config.json"

def load_config():
    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {
            "author": "Your Name",
            "license": "MIT",
            "description": "A useful project"
        }

def generate_readme(project_name, config):
    today = date.today().isoformat()

    return f"""# 🚀 {project_name}

## 📄 Description
{config.get("description")}

## 👤 Author
{config.get("author")}

## 📅 Created
{today}

## ⚙️ Features
- Easy to use
- Lightweight
- Developer-friendly

## 📦 Installation
```bash
git clone https://github.com/YOUR_USERNAME/{project_name}.git
cd {project_name}
