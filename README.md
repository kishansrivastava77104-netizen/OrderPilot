# OrderPilot 

**AI-Powered Order Status Assistant**

OrderPilot is a Python-based CLI application that uses the **Google Gemini API and function calling** to answer customer questions about order status.

Instead of guessing order details, the AI model decides when to call a Python function to retrieve real information from a local `orders.json` file.

Built as part of the **SkillMe AI Engineer Internship – Week 1: Your First Tool-Calling LLM Call**.

All order records are dummy data created for demonstration purposes.

##  Features

- AI-powered order status assistance
- Gemini function calling
- Automatic tool selection by the model
- Order lookup using Python functions
- JSON-based sample order database
- Honest handling of unknown order IDs
- Direct responses to general questions without unnecessary tool calls
- Debug mode to inspect model steps and tool results
- Environment-variable-based API key configuration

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

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Function Calling
- JSON
- python-dotenv
- Environment Variables

## ⚙️ Setup and Installation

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

### 5. Configure your API key

Create your environment file:

```powershell
Copy-Item .env.example .env
```

Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

Open `.env` and add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

If your project supports model configuration, set the model used by your application:

```env
GEMINI_MODEL=your_model_name
```

Never upload your actual `.env` file or API key to GitHub.

##  Run the Project

Start the assistant:

```powershell
.\.venv\Scripts\python.exe main.py
```

Run in debug mode:

```powershell
.\.venv\Scripts\python.exe main.py --debug
```

Debug mode displays the model steps and tool execution results.

##  Function-Calling Workflow

OrderPilot follows this process:

1. The user asks a question about an order.
2. Gemini analyzes the request.
3. The model decides whether it needs the `lookup_order_status` function.
4. Python executes the requested function.
5. The function retrieves information from `orders.json`.
6. The tool result is returned to the model.
7. Gemini generates a final natural-language response.

## Example

**Known Order**

```text
User: Where is order A123?

OrderPilot: Order A123 (Wireless Earbuds for Aarav Sharma)
has been shipped and is estimated to be delivered on
2026-12-25.
```

**Unknown Order**

```text
User: Check order XYZ999

OrderPilot: I couldn't find an order with the ID XYZ999.
Please check the order ID and try again.
```

##  Quick Checks

- [ ] Known order ID returns correct information.
- [ ] Unknown order ID returns a not-found response.
- [ ] General questions can be answered without an unnecessary tool call.
- [ ] Debug mode displays the tool-calling process.
- [ ] Missing API key produces a clear error message.
- [ ] API keys are not committed to GitHub.

## Learning Outcomes

Through this project, I learned:

- How LLM function calling works.
- How to define and connect Python tools to an AI model.
- How to process model-requested function calls.
- How to return tool results to an LLM.
- How to build a simple AI-powered CLI application.
- How to manage API keys using environment variables.

##  Internship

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
