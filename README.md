<div align="center">

# 🤖 Locabot

### Your Mac, controlled by AI — entirely local.

Smart model routing keeps simple chats fast.  
Complex tasks get the power they need.

<br>

[![Python](https://img.shields.io/badge/Python-3.11+-3776ab?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Ollama](https://img.shields.io/badge/Ollama-Local_AI-000000?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.ai)
[![macOS](https://img.shields.io/badge/macOS-Native-000000?style=for-the-badge&logo=apple&logoColor=white)](https://apple.com/macos)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<br>

```
You: set volume to 50 and turn on dark mode
[router] simple → 0.8B model
AI: Done! Volume set to 50 and dark mode is now on.
```

</div>

<br>

## Why Locabot?

Most AI assistants send your data to the cloud. Locabot runs **100% on your Mac** using Ollama — no API keys, no subscriptions, no data leaving your machine.

The secret sauce? **Smart routing.** A tiny classifier decides if your request is simple ("what's the battery?") or complex ("explain this code"). Simple tasks hit a fast 0.8B model. Complex ones get the full 4B model. You get speed *and* capability.

<br>

## ⚡ Quick Start

```bash
# 1. Clone
git clone https://github.com/yourusername/locabot.git && cd locabot

# 2. Setup
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 3. Pull models
ollama pull qwen3.5:0.8b    # Fast (simple tasks)
ollama pull qwen3.5:4b      # Capable (complex tasks)
ollama pull laya            # Router

# 4. Run
python main.py
```

<br>

## 🎛️ What Can It Do?

<table>
<tr>
<td width="50%">

### 🔊 Sound
- Get/set volume (0-100)
- Mute/unmute
- Play, pause, skip tracks
- Control Music or Spotify

</td>
<td width="50%">

### 💡 Display
- Adjust brightness
- Toggle dark mode
- Take screenshots
- Sleep display

</td>
</tr>
<tr>
<td width="50%">

### 📱 Applications
- List installed apps
- Open any app by name
- Quit running apps
- Open URLs in browser

</td>
<td width="50%">

### ⚡ System
- Check battery status
- Toggle Wi-Fi
- Read/write clipboard
- Show notifications

</td>
</tr>
</table>

<br>

## 🏗️ How It Works

```
                          ┌──────────────┐
                          │     You      │
                          └──────┬───────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────┐
│                        Laya Router                          │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  "Is this simple or complex?"                        │   │
│  │   → Greetings, facts, device status    → simple      │   │
│  │   → Coding, planning, explanations     → complex     │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────┬───────────────────────────────────┘
                          │
            ┌─────────────┴─────────────┐
            ▼                           ▼
     ┌─────────────┐             ┌─────────────┐
     │   qwen 0.8B │             │   qwen 4B   │
     │    (fast)   │             │  (capable)  │
     └──────┬──────┘             └──────┬──────┘
            │                           │
            └─────────────┬─────────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │     macOS Tools       │
              │  (AppleScript + CLI)  │
              └───────────────────────┘
```

<br>

## 📁 Project Structure

```
locabot/
├── main.py       # Agent setup & chat loop
├── router.py     # SystemOne-based model routing  
├── tools.py      # macOS control tools
├── requirements.txt
└── pyproject.toml
```

<br>

## ⚙️ Configuration

**Switch models** in `main.py`:
```python
models = {
    "simple": ChatOllama(model="qwen3.5:0.8b"),   # Swap for any Ollama model
    "complex": ChatOllama(model="qwen3.5:4b"),
}
```

**Adjust routing confidence** in `router.py`:
```python
if answer["confidence"] < 0.5:   # Lower = more cautious (uses big model more)
    return "complex"
```

<br>

## 🔒 Security

| ✓ Safe | ✗ Blocked |
|--------|-----------|
| AppleScript via `argv` (no injection) | Arbitrary shell commands |
| Validated `http/https` URLs only | File system access |
| Command timeouts | Privilege escalation |

<br>

## 📄 License

MIT — do whatever you want.

<br>

---

<div align="center">
<sub>Built with Ollama · Runs on your Mac · Keeps your data yours</sub>
</div>
