# OrderPilot

**OrderPilot** is a Python-based CLI order status assistant powered by Google's Gemini API and function calling.

It allows users to ask questions about their orders in natural language. Gemini decides when to call a Python function to retrieve order details from a local JSON database and generates a helpful response.

## Features

- AI-powered order status assistant
- Gemini function calling
- Automatic order lookup using Python
- Local order database (`orders.json`)
- Handles existing and unknown order IDs
- Debug mode to inspect model steps and tool results
- Environment variable support for API key security

## Tech Stack

- Python
- Google Gemini API
- Google Gen AI SDK
- Function Calling
- JSON
- python-dotenv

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

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/kishansrivastava77104-netizen/OrderPilot.git
cd OrderPilot
```

### 2. Create a virtual environment

```powershell
py -m venv .venv
```

### 3. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Configure API Key

Get your Gemini API key from:

https://aistudio.google.com/apikey

Create a `.env` file by copying the example:

```powershell
Copy-Item .env.example .env
```

Add your API key inside `.env`:

```env
GEMINI_API_KEY=your_api_key_here
```

**Important:** Never upload your actual `.env` file or API key to GitHub.

## Run the Project

Start the application:

```powershell
.\.venv\Scripts\python.exe main.py
```

To enable debug mode:

```powershell
.\.venv\Scripts\python.exe main.py --debug
```

Debug mode helps inspect model steps and tool execution results.

## Function-Calling Workflow

OrderPilot demonstrates how an LLM can interact with Python functions.

1. The user enters an order-related question.
2. Gemini analyzes the request.
3. Gemini decides whether to call `lookup_order_status`.
4. Python executes the function and retrieves order information from `orders.json`.
5. The tool result is sent back to Gemini.
6. Gemini generates a natural-language response.

This workflow demonstrates the practical use of AI function calling and tool integration.

## Example

**User:**
```text
What is the status of my order A123?
```

**Assistant:**
```text
Your order A123 is shipped.
Expected delivery: 2026-12-25.
```

*Example output based on the sample order data.*

For an unknown order ID, the assistant reports that the order could not be found.

## Quick Checks

You can test the order lookup function directly:

```powershell
.\.venv\Scripts\python.exe -c "from main import lookup_order_status as f; print(f('A123')); print(f('')); print(f(None))"
```

Check the following cases:

- Existing order ID returns order details.
- Unknown order ID returns a not-found response.
- General questions can be answered without an order lookup.
- Missing API key produces an appropriate error message.
- Debug mode displays tool execution details.

## Learning Outcomes

Through this project, I explored:

- LLM integration with Python
- Gemini API usage
- Function calling and tool execution
- Connecting AI models with local data
- Environment variable management
- Building command-line AI applications

## Internship

This project was developed as part of the remote **AI Engineer Internship** at [SkillMe](https://www.skill-me-intern.in/).

The Week 1 milestone was reviewed and approved by the SkillMe team.

[![SkillMe AI Engineer Internship](https://img.shields.io/static/v1?label=SkillMe&message=AI%20Engineer%20Internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3741)

**Verified Proof of Work:**

https://www.skill-me-intern.in/portfolio.html?student_id=3741

## Author

**Kishan Srivastava**

GitHub: https://github.com/kishansrivastava77104-netizen
