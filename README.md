\# 🧠 NeuraDesk — Intelligent NLP FAQ Chatbot



\### CodeAlpha Internship Project | Artificial Intelligence \& NLP



NeuraDesk is an intelligent FAQ chatbot designed to answer user questions through Natural Language Processing (NLP), semantic similarity matching, and a structured knowledge base.



The application provides a modern interactive chat interface with a Python FastAPI backend, persistent chat history, FAQ management, and intelligent response matching.



\---



\## 🚀 Project Overview



Traditional FAQ systems require users to search through predefined questions and answers manually.



NeuraDesk simplifies this process by allowing users to ask questions in natural language and receive relevant answers automatically.



The system combines semantic FAQ retrieval with a local knowledge base to provide useful responses for supported topics.



\## ✨ Key Features



\- 💬 Interactive chatbot interface

\- 🧠 NLP-based semantic FAQ matching

\- 🔍 Natural language question processing

\- 📚 Local knowledge base for common technical topics

\- ⚡ Fast API-powered backend using FastAPI

\- 🗃️ SQLite database for FAQ and chat history storage

\- 📊 Response confidence and matching information

\- 🔄 Suggested questions and fallback responses

\- 🧪 Backend testing support

\- 🌐 React + TypeScript responsive frontend

\- 📖 Interactive API documentation using Swagger UI



\## 🛠️ Tech Stack



\### Frontend

\- React

\- TypeScript

\- Vite

\- HTML5

\- CSS3



\### Backend

\- Python

\- FastAPI

\- Uvicorn

\- SQLAlchemy

\- Sentence Transformers

\- NumPy



\### Database

\- SQLite



\### NLP / AI

\- Sentence Transformers (`all-MiniLM-L6-v2`)

\- Semantic similarity-based FAQ retrieval

\- Local knowledge base and keyword-based matching



\## 🏗️ Project Architecture



```text

NeuraDesk/

│

├── backend/

│   ├── main.py

│   ├── chatbot.py

│   ├── database.py

│   ├── models.py

│   ├── requirements.txt

│   ├── test\_chatbot.py

│   └── services/

│

├── frontend/

│   ├── src/

│   │   ├── App.tsx

│   │   ├── App.css

│   │   ├── index.css

│   │   └── main.tsx

│   ├── public/

│   ├── package.json

│   └── vite.config.ts

│

├── .gitignore

└── README.md

```



\## ⚙️ Installation \& Setup



\### Prerequisites



\- Python 3.10+

\- Node.js and npm

\- Git



\### 1. Clone the Repository



```bash

git clone https://github.com/Vedantwadibhasme/CodeAlpha\_Intelligent\_NLP\_FAQ\_Chatbot.git

cd CodeAlpha\_Intelligent\_NLP\_FAQ\_Chatbot

```



\### 2. Setup Backend



```bash

cd backend

python -m venv venv

```



Activate the virtual environment.



\*\*Windows PowerShell:\*\*



```powershell

..\\venv\\Scripts\\Activate.ps1

```



Install dependencies:



```bash

python -m pip install -r requirements.txt

```



\### 3. Start Backend Server



```bash

python -m uvicorn main:app --reload

```



Backend URL:



http://127.0.0.1:8000



API Documentation:



http://127.0.0.1:8000/docs



\### 4. Setup Frontend



Open a new terminal:



```bash

cd frontend

npm install

```



\### 5. Run Frontend



```bash

npm run dev

```



Frontend URL:



http://localhost:5173



\## 🔌 API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Backend welcome page |

| GET | `/api/health` | Check backend status |

| POST | `/api/chat` | Send question and receive chatbot response |

| GET | `/api/faqs` | Retrieve available FAQs |

| GET | `/api/history` | Retrieve chat history |

| GET | `/api/unanswered` | Retrieve unanswered questions |



\### Example Chat Request



```json

{

&#x20; "question": "What is Python?"

}

```



\### Example Response



```json

{

&#x20; "success": true,

&#x20; "answer": "Python is a high-level programming language...",

&#x20; "confidence": 0.95,

&#x20; "matched": null,

&#x20; "suggestions": \[],

&#x20; "source": "local"

}

```



\*Example response structure; actual answer and confidence values depend on the query and matching logic.\*



\## 🧪 Testing



Run backend tests from the backend directory:



```bash

python -m pytest

```



API endpoints can also be tested through Swagger UI:



http://127.0.0.1:8000/docs



\## 🎯 Project Objectives



\- Build a practical NLP-based chatbot application

\- Understand semantic similarity and FAQ retrieval

\- Integrate frontend and backend technologies

\- Implement persistent data storage

\- Develop REST APIs using FastAPI

\- Create an interactive and user-friendly chat experience



\## 🔮 Future Enhancements



\- Integrate a reliable free or open-source generative AI model

\- Expand the FAQ dataset and knowledge base

\- Add multilingual question-answering support

\- Implement admin dashboard for FAQ management

\- Add user authentication and role-based access

\- Improve contextual conversation handling

\- Deploy the application to a cloud platform

\- Add advanced analytics and chatbot performance monitoring



\## 👨‍💻 Developer



\*\*Vedant Wadibhasme\*\*



B.Tech — Electronics and Computer Science  

Ramdeobaba University, Nagpur



\### Internship



CodeAlpha — Artificial Intelligence / NLP Project



\## 📄 License



This project is developed for educational and internship purposes. Add an open-source license if you intend to distribute or reuse it under specific terms.



\---



⭐ If you find this project interesting, feel free to explore the repository and provide feedback.



\*\*Repository:\*\*  

https://github.com/Vedantwadibhasme/CodeAlpha\_Intelligent\_NLP\_FAQ\_Chatbot



