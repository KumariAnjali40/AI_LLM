import json
import re
import os
import ollama
from database import get_schema, run_query, get_database

MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")


def _extract_email(text: str) -> str | None:
    match = re.search(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}", text)
    return match.group(0) if match else None


def _fetch_user_by_email(email: str) -> dict:
    """Directly query Users collection — no LLM involved."""
    db = get_database()
    user = db.Users.find_one({"Email": email})
    if not user:
        return {"found": False, "email": email}
    doc = {k: v for k, v in user.items() if k != "_id"}
    return {"found": True, "email": email, "user": doc}


def _answer_from_data(question: str, data: dict) -> str:
    """Ask LLM to answer using ONLY the provided real data."""
    context = json.dumps(data, default=str, indent=2)
    prompt = f"""You are a database assistant. Answer the question using ONLY the data below.

REAL DATA FROM DATABASE:
{context}

QUESTION: {question}

Rules:
- Use ONLY the data above. Never invent values.
- If a field is null/None/missing, say it is not set.
- Be direct and concise.
"""
    resp = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}])
    return resp.message.content


QUERY_PROMPT = """\
You are a MongoDB expert. Generate a SINGLE pymongo Python expression to answer the question.

DATABASE SCHEMA:
{schema}

KEY FACTS:
- Main user collection: "Users" (capital U), email field: "Email" (capital E), platform fee: "platformFee"
- creatorId in other collections = MongoDB ObjectId of the user, NOT email
- Use projection to fetch only needed fields

Output ONLY the Python expression, nothing else. No explanation. No markdown.
Expression must work with eval() where `db` is a pymongo Database object.

Examples of valid expressions:
  db.Users.find_one({{"Email": "x@y.com"}}, {{"platformFee": 1, "_id": 0}})
  list(db.Users.find({{}}, {{"Email": 1, "platformFee": 1, "_id": 0}}).limit(10))
  db.Users.count_documents({{"platformFee": {{"$gt": 0}}}})

QUESTION: {question}

Expression:"""


class MongoAgent:
    def __init__(self):
        self.schema = get_schema()
        self.history: list[dict] = []

    def refresh_schema(self):
        self.schema = get_schema()

    def ask(self, question: str) -> str:
        self.history.append({"role": "user", "content": question})

        # --- Fast path: email detected → query directly, no LLM query generation ---
        email = _extract_email(question)
        if email:
            data = _fetch_user_by_email(email)
            answer = _answer_from_data(question, data)
            self.history.append({"role": "assistant", "content": answer})
            return answer

        # --- Slow path: LLM generates the query expression ---
        schema_str = self._compact_schema()
        query_prompt = QUERY_PROMPT.format(schema=schema_str, question=question)

        gen = ollama.chat(model=MODEL, messages=[{"role": "user", "content": query_prompt}])
        raw_expr = gen.message.content.strip()

        # Strip accidental markdown
        raw_expr = re.sub(r"^```[a-z]*\n?", "", raw_expr)
        raw_expr = re.sub(r"\n?```$", "", raw_expr)
        raw_expr = raw_expr.strip()

        try:
            result = run_query(raw_expr)
            result_str = json.dumps(result, default=str, indent=2)
            if len(result_str) > 5000:
                result_str = result_str[:5000] + "\n... (truncated)"
        except Exception as e:
            result_str = f"Query failed: {e}\nExpression tried: {raw_expr}"

        answer = _answer_from_data(question, {"query_result": result_str})
        self.history.append({"role": "assistant", "content": answer})
        return answer

    def _compact_schema(self) -> str:
        lines = []
        for name, info in self.schema.items():
            lines.append(f"  {name} ({info['document_count']} docs): {info['fields']}")
        return "\n".join(lines)

    def clear_history(self):
        self.history = []
