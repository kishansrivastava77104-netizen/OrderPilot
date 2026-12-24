# OrderPilot 

**CLI Order Status Assistant powered by Google Gemini**

OrderPilot is a CLI order status assistant built in Python using the Gemini Interactions API and function calling. The model decides when it needs to look up an order from `orders.json` and when it can reply directly without calling a tool.

Built for the **SkillMe AI Engineer Internship – Week 1: Your First Tool-Calling LLM Call**.

All data in `orders.json` is dummy data created for demonstration purposes.

## Features

- AI-powered order status assistant
- Gemini API integration
- Function calling with Python
- Automatic tool selection by the model
- Order lookup from JSON data
- Handles unknown order IDs honestly
- Answers general questions without unnecessary tool calls
- Debug mode to inspect raw model steps and tool results
- API key management using environment variables

## Project Structure

```text
OrderPilot/
│
├── main.py
├── orders.json
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK (`google-genai`)
- Function Calling
- JSON
- python-dotenv
- Environment Variables

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/kishansrivastava77104-netizen/OrderPilot.git
```

### 2. Navigate to the project directory

```bash
cd OrderPilot
```

### 3. Create a virtual environment

**PowerShell:**

```powershell
py -m venv .venv
```

### 4. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 5. Create your environment file

**PowerShell:**

```powershell
Copy-Item .env.example .env
```

**CMD:**

```bat
copy .env.example .env
```

Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey) and add it to `.env`:

```env
GEMINI_API_KEY=your_key_here
```

The default model is configured in the project. If you need to change it, use the model setting supported by your `main.py`:

```env
GEMINI_MODEL=your_model_name
```

Never upload your actual `.env` file or API key to GitHub.

## Run the Project

Start OrderPilot:

```powershell
.\.venv\Scripts\python.exe main.py
```

Run in debug mode:

```powershell
.\.venv\Scripts\python.exe main.py --debug
```

`--debug` prints the raw model steps and tool results.

## Function-Calling Workflow

OrderPilot follows this process:

1. The user enters an order-related question.
2. Gemini analyzes the user's request.
3. The model decides whether it needs to call `lookup_order_status`.
4. Python executes the requested function.
5. The function retrieves order information from `orders.json`.
6. The tool result is sent back to Gemini.
7. Gemini generates a final natural-language response using the retrieved information.

This allows the model to answer order-related questions using tool-grounded data instead of guessing.

## Example

### Known Order

```text
User: Where is order A123?

OrderPilot: Order A123 (Wireless Earbuds for Aarav Sharma)
has been shipped and is estimated to be delivered on
2026-12-25.
```

### Unknown Order

```text
User: Check order XYZ999

OrderPilot: I couldn't find an order with the ID XYZ999.
Please check the order ID and try again.
```

## Quick Checks

Run the application with `--debug` and verify:

- [ ] `Where is order A123?` calls `lookup_order_status` and returns Shipped / 2026-12-25.
- [ ] `Check order XYZ999` calls `lookup_order_status` and reports not found.
- [ ] `What is Python?` replies without an unnecessary tool call.
- [ ] `Check order ###` asks for a valid ID instead of crashing.
- [ ] Pressing Enter on a blank line prints `Type a question first.`
- [ ] Running without `GEMINI_API_KEY` shows a clear missing-key message.

### Test the lookup function independently

```powershell
.\.venv\Scripts\python.exe -c "from main import lookup_order_status as f; print(f('A123')); print(f('')); print(f(None))"
```

## Learning Outcomes

Through this project, I learned:

- How LLM function calling works.
- How to define Python functions as AI tools.
- How to connect Gemini with custom Python functions.
- How to process model-requested tool calls.
- How to return tool results to an LLM.
- How to build an AI-powered CLI application.
- How to manage API keys securely using environment variables.

## Internship

This project was built during the remote [AI Engineer Internship](https://www.skill-me-intern.in/internships/ai-engineer) at [SkillMe](https://www.skill-me-intern.in/).

The Week 1 milestone was reviewed and approved by the SkillMe team.

[![SkillMe AI Engineer Internship](https://img.shields.io/static/v1?label=SkillMe&message=AI%20Engineer%20Internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3741)

**Verified Proof of Work:**

https://www.skill-me-intern.in/portfolio.html?student_id=3741

## Author

**Kishan Srivastava**

GitHub: https://github.com/kishansrivastava77104-netizen

---

⭐ If you find this project useful, consider giving it a star!
