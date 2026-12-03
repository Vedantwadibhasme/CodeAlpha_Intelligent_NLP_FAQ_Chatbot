
import { useEffect, useState } from "react";
import "./App.css";

type Suggestion = {
  id: number;
  question: string;
  answer: string;
  category: string;
  confidence: number;
};

type ChatResponse = {
  success: boolean;
  answer: string;
  confidence: number;
  matched: {
    id: number;
    question: string;
    category: string;
  } | null;
  suggestions: Suggestion[];
};

type Message = {
  role: "user" | "bot";
  text: string;
  confidence?: number;
  suggestions?: Suggestion[];
};

const API_URL = "http://127.0.0.1:8000";

const quickQuestions = [
  "How can I reset my password?",
  "How can I track my order?",
  "What are your business hours?",
  "How can I contact customer support?",
];

function App() {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "bot",
      text: "Hello! 👋 Welcome to Intelligent FAQ Support. I'm your AI-powered assistant. Ask me anything about accounts, orders, payments, or support.",
    },
  ]);

  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    fetch(`${API_URL}/api/health`)
      .then((res) => res.json())
      .then(() => setConnected(true))
      .catch(() => setConnected(false));
  }, []);

  async function sendMessage(text?: string) {
    const userQuestion = (text ?? question).trim();

    if (!userQuestion || loading) return;

    setMessages((previous) => [
      ...previous,
      { role: "user", text: userQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/api/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: userQuestion,
        }),
      });

      if (!response.ok) {
        throw new Error("Backend request failed");
      }

      const data: ChatResponse = await response.json();

      setMessages((previous) => [
        ...previous,
        {
          role: "bot",
          text: data.answer,
          confidence: data.confidence,
          suggestions: data.suggestions,
        },
      ]);
    } catch {
      setMessages((previous) => [
        ...previous,
        {
          role: "bot",
          text: "Unable to connect to the chatbot server. Please ensure the FastAPI backend is running on port 8000.",
        },
      ]);

      setConnected(false);
    } finally {
      setLoading(false);
    }
  }

  function clearChat() {
    setMessages([
      {
        role: "bot",
        text: "Chat cleared! How can I help you today?",
      },
    ]);
  }

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">N</div>
          <div>
            <h2>NeuraDesk</h2>
            <span>INTELLIGENT SUPPORT</span>
          </div>
        </div>

        <div className="sidebar-label">WORKSPACE</div>

        <button className="nav-item active">
          <span>◉</span> AI Assistant
        </button>

        <button
          className="nav-item"
          onClick={() =>
            document
              .getElementById("suggestions")
              ?.scrollIntoView({ behavior: "smooth" })
          }
        >
          <span>▤</span> FAQ Explorer
        </button>

        <div className="sidebar-label">POPULAR QUESTIONS</div>

        {quickQuestions.map((item, index) => (
          <button
            className="sidebar-question"
            key={index}
            onClick={() => sendMessage(item)}
          >
            <span>↗</span>
            {item}
          </button>
        ))}

        <div className="sidebar-bottom">
          <div className="mini-avatar">AI</div>
          <div>
            <strong>AI Support Engine</strong>
            <span>Semantic NLP · Local Model</span>
          </div>
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div>
            <h3>AI Assistant</h3>
            <p>Your intelligent customer support companion</p>
          </div>

          <div className="topbar-right">
            <span className={`status ${connected ? "online" : "offline"}`}>
              <span className="status-dot" />
              {connected ? "Backend Connected" : "Backend Offline"}
            </span>

            <button className="clear-button" onClick={clearChat}>
              ↻ New Chat
            </button>
          </div>
        </header>

        <section className="chat-area">
          <div className="welcome">
            <div className="welcome-icon">✦</div>
            <h1>How can I help you today?</h1>
            <p>
              Ask a question in your own words. Our semantic NLP engine
              finds the most relevant answer from the FAQ knowledge base.
            </p>
          </div>

          <div className="messages">
            {messages.map((message, index) => (
              <div
                className={`message-row ${message.role}`}
                key={index}
              >
                <div className="message-avatar">
                  {message.role === "bot" ? "✦" : "U"}
                </div>

                <div className="message-content">
                  <div className="message-name">
                    {message.role === "bot" ? "NeuraDesk AI" : "You"}
                  </div>

                  <div className="message-bubble">
                    {message.text}
                  </div>

                  {message.role === "bot" &&
                    message.confidence !== undefined &&
                    message.confidence > 0 && (
                      <div className="confidence">
                        <span>Semantic similarity</span>
                        <strong>
                          {(message.confidence * 100).toFixed(1)}%
                        </strong>
                      </div>
                    )}

                  {message.suggestions &&
                    message.suggestions.length > 0 && (
                      <div className="related">
                        <p>Related questions</p>

                        {message.suggestions.map((suggestion) => (
                          <button
                            key={suggestion.id}
                            onClick={() =>
                              sendMessage(suggestion.question)
                            }
                          >
                            {suggestion.question} <span>→</span>
                          </button>
                        ))}
                      </div>
                    )}
                </div>
              </div>
            ))}

            {loading && (
              <div className="message-row bot">
                <div className="message-avatar">✦</div>
                <div className="message-bubble typing">
                  AI is analyzing your question...
                  <span className="typing-dots"> ● ● ●</span>
                </div>
              </div>
            )}
          </div>

          <div className="quick-section" id="suggestions">
            <p>TRY ASKING</p>

            <div className="quick-grid">
              {quickQuestions.map((item, index) => (
                <button key={index} onClick={() => sendMessage(item)}>
                  <span>✧</span>
                  {item}
                  <b>↗</b>
                </button>
              ))}
            </div>
          </div>
        </section>

        <footer className="composer-area">
          <form
            className="composer"
            onSubmit={(event) => {
              event.preventDefault();
              sendMessage();
            }}
          >
            <input
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Ask anything about your account, orders or support..."
              disabled={loading}
            />

            <button
              type="submit"
              disabled={loading || !question.trim()}
            >
              Send <span>➤</span>
            </button>
          </form>

          <p className="footer-note">
            Powered by Sentence Transformers · NumPy Semantic Search · FastAPI
          </p>
        </footer>
      </main>
    </div>
  );
}

export default App;
