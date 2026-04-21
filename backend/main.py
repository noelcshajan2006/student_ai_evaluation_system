from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
from apscheduler.schedulers.background import BackgroundScheduler

app = FastAPI()

print("🔥 NEW CLEAN BACKEND RUNNING")   # 👈 ADD HERE

# =========================
# 🔥 CORS FIX
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# 📦 MODEL
# =========================
class Assignment(BaseModel):
    content: str


# =========================
# 🗄️ DATABASE
# =========================
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT,
    score INTEGER,
    result TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

conn.commit()

# Default user
cursor.execute("SELECT * FROM users WHERE username='admin'")
if not cursor.fetchone():
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("admin", "1234")
    )
    conn.commit()


# =========================
# 🤖 SIMPLE AI LOGIC
# =========================
def validation_agent(content):
    return bool(content and content.strip())


def analysis_agent(content):
    words = len(content.split())
    lines = len(content.split("\n"))
    return f"Content has {words} words and {lines} lines."


def scoring_agent(content):
    words = len(content.split())

    if words < 10:
        return 20
    elif words < 30:
        return 40
    elif words < 60:
        return 70
    else:
        return 90


def feedback_agent(content):
    words = len(content.split())

    if words < 10:
        return "Too short. Add more content."
    elif words < 30:
        return "Needs improvement. Add more explanation."
    elif words < 60:
        return "Good content. Can improve depth."
    else:
        return "Excellent detailed assignment!"


def grammar_agent(content):
    if "." in content:
        return "Basic grammar looks correct."
    else:
        return "Try using proper sentences with punctuation."


# =========================
# 🧠 SUPER AGENT
# =========================
def super_agent(content):

    if not validation_agent(content):
        return 0, "❌ Empty assignment"

    analysis = analysis_agent(content)
    score = scoring_agent(content)
    feedback = feedback_agent(content)
    grammar = grammar_agent(content)

    final_output = f"""
ANALYSIS:
{analysis}

SCORE:
{score}

FEEDBACK:
{feedback}

GRAMMAR:
{grammar}
"""

    return score, final_output


# =========================
# 🔐 LOGIN API
# =========================
@app.post("/login")
def login(user: dict):
    username = user.get("username")
    password = user.get("password")

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    if cursor.fetchone():
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")


# =========================
# 🔐 EVALUATE API
# =========================
@app.post("/evaluate")
def evaluate(data: Assignment, username: str = "", password: str = ""):

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    if not cursor.fetchone():
        raise HTTPException(status_code=401, detail="Unauthorized")

    score, result = super_agent(data.content)

    cursor.execute(
        "INSERT INTO history (content, score, result) VALUES (?, ?, ?)",
        (data.content, score, result)
    )
    conn.commit()

    return {
        "score": score,
        "result": result
    }


# =========================
# 📜 HISTORY API
# =========================
@app.get("/history")
def get_history():
    cursor.execute("SELECT content, score, result FROM history")
    rows = cursor.fetchall()

    return [
        {"content": r[0], "score": r[1], "result": r[2]}
        for r in rows
    ]


# =========================
# ⏱️ SCHEDULER
# =========================
def scheduled_task():
    print("🔄 Scheduler running...")


scheduler = BackgroundScheduler()
scheduler.add_job(scheduled_task, "interval", seconds=60)
scheduler.start()