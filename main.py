import json
import os
import re
import sys
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

ROOT = Path(__file__).parent
ORDERS_FILE = ROOT / "orders.json"
DEFAULT_MODEL = "gemini-3.8-flash"
ID_PATTERN = re.compile(r"[A-Z0-9]{1,20}")

SYSTEM_PROMPT = (
    "You are OrderPilot, an order status assistant. "
    "For questions about a specific order, call lookup_order_status and stick to what it returns. "
    "Never make up order details. If no order ID is given, ask for one. "
    "If an order isn't found, say so clearly. Answer general questions directly without calling the tool."
)

ORDER_TOOL = {
    "type": "function",
    "name": "lookup_order_status",
    "description": "Fetch status and estimated delivery date for an order ID.",
    "parameters": {
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "Order ID, e.g. A123",
            }
        },
        "required": ["order_id"],
    },
}


def lookup_order_status(order_id):
    if not isinstance(order_id, str):
        return {"found": False, "error": "Order ID must be text."}

    cleaned = order_id.strip().upper()
    if not ID_PATTERN.fullmatch(cleaned):
        return {"found": False, "error": "Order ID can only have letters and numbers."}

    try:
        orders = json.loads(ORDERS_FILE.read_text(encoding="utf-8"))
        for item in orders:
            if item["order_id"] == cleaned:
                return {"found": True, **item}
    except (OSError, ValueError, KeyError, TypeError):
        return {"found": False, "error": "Could not read orders file."}

    return {"found": False, "order_id": cleaned, "message": "Order not found."}


def execute_tool(name, args):
    if name != "lookup_order_status":
        return {"error": "Unknown tool."}
    if not isinstance(args, dict) or "order_id" not in args:
        return {"error": "Missing order_id."}
    return lookup_order_status(args["order_id"])


def handle_question(client, model, question, prev_id=None, debug=False):
    payload = question

    # cap tool rounds so a weird response can't loop forever
    for _ in range(5):
        res = client.interactions.create(
            model=model,
            input=payload,
            tools=[ORDER_TOOL],
            system_instruction=SYSTEM_PROMPT,
            previous_interaction_id=prev_id,
        )
        prev_id = res.id
        steps = res.steps or []
        calls = [s for s in steps if s.type == "function_call"]

        if debug:
            for s in steps:
                print("[debug]", s.model_dump_json(exclude_none=True, exclude={"signature"}))

        if not calls:
            if not res.output_text:
                raise ValueError("Empty response from model.")
            return res.output_text, prev_id

        results = []
        for call in calls:
            out = execute_tool(call.name, call.arguments)
            if debug:
                print("[tool]", json.dumps(out))
            results.append({
                "type": "function_result",
                "name": call.name,
                "call_id": call.id,
                "result": [{"type": "text", "text": json.dumps(out)}],
            })
        payload = results

    raise ValueError("Hit max tool call limit.")


def format_error(err):
    status = getattr(err, "status_code", None) or getattr(err, "code", None)
    msg = str(err).lower()
    err_name = type(err).__name__.lower()

    if status in (401, 403) or "api key not valid" in msg or "api_key_invalid" in msg:
        return "API key looks invalid. Double-check GEMINI_API_KEY in .env."
    if status == 429:
        return "Rate limit hit. Wait a bit and try again."
    if status == 404:
        return "Model not found. Try setting GEMINI_MODEL in .env (e.g. gemini-3.5-flash-lite)."
    if status == 503 or "service_unavailable" in msg or "high demand" in msg:
        return "Model is busy right now (503). Try again later or switch GEMINI_MODEL in .env."
    if "connect" in err_name or "timeout" in err_name:
        return "Network timeout or connection issue. Check your internet and try again."
    if isinstance(err, ValueError):
        return "Got an unexpected response from Gemini. Try asking again."
    return f"Request failed ({type(err).__name__}, status {status})."


def main():
    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or api_key == "your_api_key_here":
        sys.exit("Missing GEMINI_API_KEY. Copy .env.example to .env and paste your key.")

    model = os.getenv("GEMINI_MODEL", "").strip() or DEFAULT_MODEL
    debug = "--debug" in sys.argv

    http_opts = types.HttpOptions(
        timeout=30000,
        retry_options=types.HttpRetryOptions(attempts=2),
    )
    client = genai.Client(api_key=api_key, http_options=http_opts)
    prev_id = None

    print(f"OrderPilot ready ({model}). Type 'exit' to quit.")
    while True:
        try:
            q = input("\nUser: ").strip()
        except (KeyboardInterrupt, EOFError):
            break

        if q.lower() in {"exit", "quit"}:
            break
        if not q:
            print("Type a question first.")
            continue

        try:
            reply, prev_id = handle_question(client, model, q, prev_id, debug)
            print(f"OrderPilot: {reply}")
        except (KeyboardInterrupt, EOFError):
            break
        except Exception as err:
            print(f"OrderPilot: {format_error(err)}")

    print("\nBye!")


if __name__ == "__main__":
    main()
