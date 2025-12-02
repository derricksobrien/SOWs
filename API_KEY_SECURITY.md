# API Key Security Guide

Your API key is currently exposed in `sow_process1.py`. Here are **3 secure methods** to protect it:

---

## ✅ Method 1: Environment Variables (.env file) - **RECOMMENDED**

### Setup:
1. Copy the example file:
   ```powershell
   Copy-Item .env.example .env
   ```

2. Edit `.env` and add your real API key:
   ```
   OPENAI_API_KEY=sk-proj-nIOJS8UMhRwQErnUojk-N648QYtyQLH1...
   ROOT_FOLDER_PATH=C:\Users\derri\OneDrive\Clients\Contracts
   AI_MODEL=gpt-4o
   ```

3. Use `sow_with_env.py` instead of `sow_process1.py`:
   ```powershell
   python sow_with_env.py
   ```

### Why this works:
- `.env` is in `.gitignore` (never committed)
- `.env.example` shows the format without real secrets
- Industry standard for credential management

---

## ✅ Method 2: Separate Key File (key.txt)

### Setup:
1. Create `key.txt` with your API key:
   ```powershell
   "sk-proj-nIOJS8UMhRwQErnUojk-N648QYtyQLH1..." | Out-File -Encoding utf8 key.txt
   ```

2. Use `sow_with_keyfile.py`:
   ```powershell
   python sow_with_keyfile.py
   ```

### Why this works:
- `key.txt` is in `.gitignore` (never committed)
- Simple - no extra dependencies
- Easy to update key

---

## ✅ Method 3: Windows Environment Variables

### Setup:
1. Set environment variable (PowerShell):
   ```powershell
   [System.Environment]::SetEnvironmentVariable('OPENAI_API_KEY', 'sk-proj-your-key-here', 'User')
   ```

2. Modify your script to read it:
   ```python
   import os
   API_KEY = os.environ.get('OPENAI_API_KEY')
   ```

3. Restart your terminal for changes to take effect

### Why this works:
- Stored in Windows user profile (system-level)
- Never appears in code
- Works across all Python projects

---

## 🔒 Security Checklist

- [x] Created `.gitignore` (blocks `.env`, `key.txt`, `*.key`)
- [x] Created `.env.example` (template without secrets)
- [ ] **ACTION NEEDED**: Remove hardcoded key from `sow_process1.py`
- [ ] **ACTION NEEDED**: Rotate your API key (it's been exposed)

---

## ⚠️ URGENT: Your Current Key is Exposed

Your API key in `sow_process1.py` (line 13) is visible in this conversation and may be in git history.

**Recommended actions:**
1. Go to https://platform.openai.com/api-keys
2. Revoke the exposed key: `sk-proj-nIOJS8UMhRwQErnUojk-N648QY...`
3. Generate a new key
4. Save it using Method 1 or 2 above
5. Never commit the new key to git

---

## 📝 Quick Start (Recommended Path)

```powershell
# 1. Create your .env file
Copy-Item .env.example .env
notepad .env  # Edit and add your NEW API key

# 2. Test with the secure version
python sow_with_env.py

# 3. Verify .env is NOT tracked by git
git status  # Should NOT show .env
```
