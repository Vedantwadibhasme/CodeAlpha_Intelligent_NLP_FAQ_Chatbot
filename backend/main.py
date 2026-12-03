
import re
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import Base, engine, SessionLocal, get_db
from models import FAQ, ChatHistory, UnansweredQuestion
from chatbot import SemanticFAQEngine


# ---------------------------------
# NLP FAQ ENGINE
# ---------------------------------

faq_engine = SemanticFAQEngine()


# ---------------------------------
# LOCAL KNOWLEDGE BASE
# ---------------------------------

KNOWLEDGE = {

    "python": """
Python is a high-level, interpreted programming language.
It is widely used in AI, machine learning, automation,
web development and data science.

Example:

def add(a, b):
    return a + b

print(add(5, 3))

Output: 8
""",

    "machine learning": """
Machine Learning (ML) is a branch of Artificial Intelligence
that allows computers to learn patterns from data.

Main types:
1. Supervised Learning - learns from labeled data.
2. Unsupervised Learning - finds patterns in unlabeled data.
3. Reinforcement Learning - learns through rewards and penalties.

Applications include fraud detection, prediction,
recommendation systems and image recognition.
""",

    "deep learning": """
Deep Learning is a subset of Machine Learning that uses
neural networks with multiple layers to learn complex patterns.

Applications:
- Image recognition
- Speech recognition
- Natural language processing
- Generative AI

Simple Python example:

from sklearn.neural_network import MLPClassifier

model = MLPClassifier(hidden_layer_sizes=(10,))
""",

    "artificial intelligence": """
Artificial Intelligence (AI) is the field of computer science
that develops systems capable of performing tasks that
normally require human intelligence.

Examples:
- Chatbots
- Computer vision
- Speech recognition
- Recommendation systems
- Robotics

Machine Learning and Deep Learning are subsets of AI.
""",

    "nlp": """
Natural Language Processing (NLP) allows computers
to understand, analyze and generate human language.

Common NLP tasks:
- Text classification
- Sentiment analysis
- Tokenization
- Named Entity Recognition
- Question Answering
- Machine Translation

Libraries: NLTK, spaCy, Transformers and Sentence Transformers.
""",

    "neural network": """
A Neural Network is a machine learning model inspired
by the structure of the human brain.

It consists of:
1. Input Layer
2. Hidden Layers
3. Output Layer

Neurons calculate weighted inputs, apply an activation
function and pass information to the next layer.

Training adjusts weights using backpropagation
and gradient descent.
""",

    "html": """
HTML stands for HyperText Markup Language.
It defines the structure of a web page.

Example:

<!DOCTYPE html>
<html>
<body>
<h1>Hello World</h1>
<p>My first webpage</p>
</body>
</html>
""",

    "css": """
CSS stands for Cascading Style Sheets.
It controls the appearance of HTML pages.

Example:

h1 {
    color: blue;
    text-align: center;
}

CSS is used for colors, layouts, spacing,
animations and responsive design.
""",

    "javascript": """
JavaScript is a programming language used to make
websites interactive.

Example:

function add(a, b) {
    return a + b;
}

console.log(add(10, 20));

JavaScript can run in browsers and on servers
using Node.js.
""",

    "react": """
React is a JavaScript library used to build
interactive user interfaces.

It uses reusable components and state.

Example:

function App() {
    return <h1>Hello React!</h1>;
}

React is commonly used with APIs and backend services.
""",

    "fastapi": """
FastAPI is a Python framework for creating APIs.

Example:

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

Run using:

uvicorn main:app --reload

FastAPI supports validation, Swagger documentation
and asynchronous programming.
""",

    "sql": """
SQL stands for Structured Query Language.
It is used to manage relational databases.

Common commands:

SELECT * FROM students;

INSERT INTO students VALUES (1, 'Amit');

UPDATE students SET name='Rahul' WHERE id=1;

DELETE FROM students WHERE id=1;

SQL databases include MySQL, PostgreSQL and SQLite.
""",

    "database": """
A database is an organized collection of data.

Types:
1. Relational databases - MySQL, PostgreSQL, SQLite
2. NoSQL databases - MongoDB, Redis

CRUD operations:
Create, Read, Update and Delete.

Databases are used in websites, applications,
chatbots and enterprise systems.
""",

    "computer network": """
A Computer Network connects devices to exchange data
and share resources.

Important concepts:
- IP Address
- TCP and UDP
- DNS
- HTTP and HTTPS
- Routers and Switches

OSI has 7 layers:
Physical, Data Link, Network, Transport,
Session, Presentation and Application.
""",

    "git": """
Git is a distributed version control system.
It tracks changes in source code.

Common commands:

git init
git add .
git commit -m "Initial commit"
git status
git log
git push

GitHub is an online platform for hosting Git repositories.
""",

    "devops": """
DevOps combines software development and IT operations.

Main practices:
- Continuous Integration
- Continuous Delivery
- Automated Testing
- Infrastructure as Code
- Monitoring

Common tools:
Git, Jenkins, Docker, Kubernetes,
Ansible and Terraform.
""",

    "api": """
API stands for Application Programming Interface.

It allows two software systems to communicate.

REST APIs commonly use:
GET - Retrieve data
POST - Create data
PUT - Update data
DELETE - Remove data

Example:

GET /api/users

APIs usually exchange JSON data.
""",

    "cloud computing": """
Cloud Computing provides computing resources
over the internet.

Service models:
- IaaS
- PaaS
- SaaS

Examples:
AWS, Microsoft Azure and Google Cloud.

Benefits include scalability, remote access
and reduced infrastructure management.
""",

    "data structure": """
Data Structures organize data efficiently.

Common structures:
- Array
- Linked List
- Stack
- Queue
- Tree
- Graph
- Hash Table

Choosing the right structure improves
program efficiency and performance.
""",

    "algorithm": """
An Algorithm is a step-by-step procedure
to solve a computational problem.

Important topics:
- Sorting
- Searching
- Recursion
- Dynamic Programming
- Greedy Algorithms
- Graph Algorithms

Time complexity describes how execution time
grows with input size.
""",

    "project": """
A good software project should solve a real problem.

Typical project components:
1. Frontend - user interface
2. Backend - application logic and APIs
3. Database - persistent data storage
4. Testing - validation and bug detection
5. Documentation - setup and usage instructions

A professional project should include a README,
screenshots, test cases and a demonstration.
""",

    "chatbot": """
A Chatbot is a software system that communicates
with users through text or voice.

Types:
1. Rule-Based Chatbot
2. NLP-Based Chatbot
3. AI Generative Chatbot

A typical chatbot pipeline:
User Input -> NLP Processing -> Intent or Knowledge Retrieval
-> Response Generation -> User Output

This NeuraDesk project uses semantic FAQ matching
and a local knowledge-based fallback system.
"""
}


# ---------------------------------
# TOPIC DETECTION
# ---------------------------------

ALIASES = {
    "ai": "artificial intelligence",
    "artificial intelligence": "artificial intelligence",
    "ml": "machine learning",
    "machine learning": "machine learning",
    "deep learning": "deep learning",
    "neural network": "neural network",
    "neural networks": "neural network",
    "natural language processing": "nlp",
    "nlp": "nlp",
    "computer networks": "computer network",
    "networking": "computer network",
    "database management": "database",
    "dbms": "database",
    "html": "html",
    "css": "css",
    "javascript": "javascript",
    "js": "javascript",
    "react": "react",
    "fastapi": "fastapi",
    "python": "python",
    "sql": "sql",
    "git": "git",
    "github": "git",
    "devops": "devops",
    "api": "api",
    "rest api": "api",
    "cloud": "cloud computing",
    "cloud computing": "cloud computing",
    "data structure": "data structure",
    "data structures": "data structure",
    "algorithm": "algorithm",
    "algorithms": "algorithm",
    "project": "project",
    "chatbot": "chatbot",
}


def get_local_answer(question: str):

    q = question.lower().strip()

    # Greetings
    if re.search(r"\b(hi|hello|hey|good morning|good evening)\b", q):
        return (
            "Hello! Welcome to NeuraDesk. "
            "Ask me about Python, AI, Machine Learning, NLP, "
            "Deep Learning, Web Development, Databases, "
            "Computer Networks or Software Projects."
        )

    if "who are you" in q or "your name" in q:
        return (
            "I am NeuraDesk, an NLP-based FAQ chatbot. "
            "I use semantic FAQ matching and a local knowledge "
            "base to answer questions."
        )

    if "thank" in q:
        return "You're welcome! Feel free to ask another question."

    if "help" in q or "what can you do" in q:
        return (
            "I can answer questions related to programming, "
            "Artificial Intelligence, Machine Learning, NLP, "
            "Deep Learning, Web Development, SQL, APIs, "
            "Computer Networks, Git, DevOps and projects."
        )

    # Detect topic keywords
    for alias, topic in ALIASES.items():

        if re.search(
            r"(?<!\w)" + re.escape(alias) + r"(?!\w)",
            q
        ):
            return KNOWLEDGE.get(topic, KNOWLEDGE.get(alias))

    return None


# ---------------------------------
# FAQ RESPONSE
# ---------------------------------


def get_faq_answer(question: str):

    try:
        result = faq_engine.get_response(question)

        if isinstance(result, dict):

            answer = (
                result.get("answer")
                or result.get("response")
                or result.get("bot_response")
            )

        elif isinstance(result, str):
            answer = result

        else:
            answer = None

        if answer:

            fallback_phrases = [
                "i'm sorry, i couldn't find a reliable answer",
                "i am sorry, i couldn't find a reliable answer",
                "could you rephrase it",
                "contact our support team",
                "i don't know",
                "no matching faq",
                "not found"
            ]

            if any(
                phrase in answer.lower()
                for phrase in fallback_phrases
            ):
                return None

            return answer

    except Exception as error:
        print("FAQ matching error:", error)

    return None

    try:
        result = faq_engine.get_response(question)

        if isinstance(result, dict):

            answer = (
                result.get("answer")
                or result.get("response")
                or result.get("bot_response")
            )

            if answer:
                return answer

        elif isinstance(result, str):

            fallback_phrases = [
                "I don't know",
                "I do not know",
                "not found",
                "no matching",
                "couldn't find",
                "could not find"
            ]

            if result.strip() and not any(
                phrase in result.lower()
                for phrase in fallback_phrases
            ):
                return result

    except Exception as error:
        print("FAQ matching error:", error)

    return None


# ---------------------------------
# FASTAPI STARTUP
# ---------------------------------

@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        faqs = db.query(FAQ).all()
        faq_engine.load_faqs(faqs)

        print(f"Loaded {len(faqs)} FAQs")
        print("NeuraDesk local knowledge system ready!")

    finally:
        db.close()

    yield


app = FastAPI(
    title="NeuraDesk Intelligent NLP FAQ Chatbot",
    description="NLP-based FAQ and knowledge chatbot",
    version="2.0",
    lifespan=lifespan
)


# ---------------------------------
# CORS
# ---------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ---------------------------------
# REQUEST MODEL
# ---------------------------------

class ChatRequest(BaseModel):
    question: str


# ---------------------------------
# HOME
# ---------------------------------

@app.get("/")
def home():
    return {
        "message": "NeuraDesk chatbot is running",
        "version": "2.0",
        "status": "active"
    }


# ---------------------------------
# HEALTH
# ---------------------------------

@app.get("/api/health")
def health():
    return {
        "success": True,
        "status": "healthy",
        "chatbot": "NeuraDesk",
        "ai_mode": "Local NLP Knowledge Base"
    }


# ---------------------------------
# CHAT API
# ---------------------------------

@app.post("/api/chat")
def chat(request: ChatRequest, db: Session = Depends(get_db)):

    question = request.question.strip()

    if not question:
        return {
            "success": False,
            "answer": "Please enter a question.",
            "confidence": 0,
            "matched": None,
            "suggestions": [],
            "source": "local"
        }

    answer = None
    confidence = 0
    matched = None
    source = "local"

    # 1. Try FAQ NLP matching
    faq_answer = get_faq_answer(question)

    if faq_answer:
        answer = faq_answer
        source = "faq"

    # 2. Try local knowledge
    if not answer:
        answer = get_local_answer(question)

    # 3. Fallback
    if not answer:

        answer = (
            "I don't have a specific answer for that question yet. "
            "I can help with Python, AI, Machine Learning, NLP, "
            "Deep Learning, Web Development, SQL, APIs, Computer "
            "Networks, Git, DevOps and Software Projects. "
            "Try asking about one of these topics."
        )

        source = "local_fallback"

        try:
            db.add(
                UnansweredQuestion(question=question)
            )
            db.commit()

        except Exception as error:
            db.rollback()
            print("Unanswered question save error:", error)

    # 4. Save conversation
    try:
        db.add(
            ChatHistory(
                user_message=question,
                bot_response=answer,
                confidence=confidence
            )
        )
        db.commit()

    except Exception as error:
        db.rollback()
        print("Chat history save error:", error)

    # 5. Return frontend-compatible response
    return {
        "success": True,
        "answer": answer,
        "confidence": confidence,
        "matched": matched,
        "suggestions": [
            "Explain Python with an example",
            "What is Machine Learning?",
            "Explain Deep Learning",
            "What is NLP?",
            "How does a chatbot work?"
        ],
        "source": source
    }


# ---------------------------------
# FAQ API
# ---------------------------------

@app.get("/api/faqs")
def get_faqs(db: Session = Depends(get_db)):

    faqs = db.query(FAQ).all()

    return [
        {
            "id": faq.id,
            "question": faq.question,
            "answer": faq.answer,
            "category": faq.category
        }
        for faq in faqs
    ]


# ---------------------------------
# CHAT HISTORY
# ---------------------------------

@app.get("/api/history")
def get_history(db: Session = Depends(get_db)):

    history = (
        db.query(ChatHistory)
        .order_by(ChatHistory.id.desc())
        .limit(50)
        .all()
    )

    return [
        {
            "id": item.id,
            "question": item.user_message,
            "answer": item.bot_response,
            "confidence": item.confidence
        }
        for item in history
    ]


# ---------------------------------
# UNANSWERED QUESTIONS
# ---------------------------------

@app.get("/api/unanswered")
def get_unanswered(db: Session = Depends(get_db)):

    questions = (
        db.query(UnansweredQuestion)
        .order_by(UnansweredQuestion.id.desc())
        .limit(50)
        .all()
    )

    return [
        {
            "id": item.id,
            "question": item.question
        }
        for item in questions
    ]
