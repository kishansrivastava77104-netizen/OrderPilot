# OrderPilot

CLI order status assistant built in Python using the Gemini Interactions API and function calling. The model decides when it needs to look up an order from `orders.json` and when it can just reply directly.

Built for the SkillMe AI Engineer Internship (Week 1). All data in `orders.json` is dummy data.

## Files
- `main.py` - tool schema, lookup function, Gemini loop, and chat CLI
- `orders.json` - 6 sample orders
- `requirements.txt` - Python packages (`google-genai`, `python-dotenv`)
- `.env.example` - template for your API key
- `.gitignore` - keeps `.env`, `.venv/`, and `__pycache__/` out of git

## Setup

PowerShell:
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

CMD:
```bat
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
```

Get a free API key from https://aistudio.google.com/apikey and put it in `.env`:
```
GEMINI_API_KEY=your_key_here
```

Default model is `gemini-3.8-flash`. If it returns 503 (busy) or isn't available on your key, set another model in `.env`, for example:
```
GEMINI_MODEL=gemini-3.5-flash-lite
```

## Run
```
.venv\Scripts\python.exe main.py
.venv\Scripts\python.exe main.py --debug
```
`--debug` prints the raw model steps and tool results.

## Example
```
User: Where is order A123?
OrderPilot: Order A123 (Wireless Earbuds for Aarav Sharma) has been shipped and is estimated to be delivered on 2026-12-25.

User: Check order XYZ999
OrderPilot: I couldn't find an order with the ID XYZ999. Please check the order ID and try again.
```

## Quick checks
With `--debug`:
- [ ] `Where is order A123?` calls `lookup_order_status` and returns Shipped / 2026-12-25
- [ ] `Check order XYZ999` calls `lookup_order_status` and says not found
- [ ] `What is Python?` replies without a tool call
- [ ] `Check order ###` asks for a valid ID instead of crashing
- [ ] Pressing Enter on a blank line prints `Type a question first.`
- [ ] Running without `GEMINI_API_KEY` shows the missing key message

Test lookup alone:
```
.venv\Scripts\python.exe -c "from main import lookup_order_status as f; print(f('A123')); print(f('')); print(f(None))"
```
