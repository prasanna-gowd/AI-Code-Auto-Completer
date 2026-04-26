# ⚡ AI Code Auto-Completer (Mini Version)

A lightweight, local AI-powered code auto-completion tool. It uses **DistilGPT2** from Hugging Face to predict and suggest the next lines of code — no API keys, no cloud, no cost.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-red?logo=streamlit)
![HuggingFace](https://img.shields.io/badge/🤗_Model-DistilGPT2-yellow)

---

## 🎯 Features

- **Instant code suggestions** from partial input
- **100% local** — runs on your machine, no internet needed after first model download
- **Adjustable settings** — control max tokens & temperature
- **Highlighted output** — original code in gray, suggestion in green
- **Example snippets** — Python, JavaScript, HTML starters built-in
- **Regenerate** — don't like the suggestion? regenerate with one click

---

## 📂 Project Structure

```
AI Code Auto-Completer/
├── app.py              # Streamlit UI
├── model.py            # Model loading & prediction
├── utils.py            # Helper functions & examples
├── requirements.txt    # Dependencies
└── README.md           # This file
```

---

## 🚀 Getting Started (VS Code)

### 1. Open the project folder in VS Code

```
File → Open Folder → select "AI Code Auto-Completer"
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> ⏳ First install downloads PyTorch (~2 GB). The DistilGPT2 model (~330 MB) downloads on first run.

### 4. Run the app

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**.

---

## 💡 Example Usage

| Input | Suggested Output |
|---|---|
| `def fibonacci(n):\n    if n <= 1:\n        return n` | `return fibonacci(n-1) + fibonacci(n-2)` |
| `numbers = [1, 2, 3, 4, 5]\nfor num in numbers:` | `print(num)` |
| `class Calculator:\n    def __init__(self):` | `self.result = 0` |

> Outputs vary due to sampling. Adjust **temperature** (lower = more deterministic).

---

## ⚙️ Configuration

| Setting | Range | Default | Effect |
|---|---|---|---|
| Max Tokens | 16 – 128 | 64 | Length of generated code |
| Temperature | 0.1 – 1.5 | 0.7 | Creativity (lower = safer) |

---

## 🛠️ Tech Stack

- **Python 3.8+**
- **Streamlit** — UI framework
- **Hugging Face Transformers** — model inference
- **PyTorch** — backend engine
- **DistilGPT2** — lightweight 82M parameter model

---

## 📝 Notes

- No GPU required — runs on CPU
- Model is cached in `~/.cache/huggingface/` after first download
- No training involved — uses pretrained weights only
- Supports any text-based language (Python, JS, HTML, etc.)
