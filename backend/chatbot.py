
import numpy as np
from sentence_transformers import SentenceTransformer


# ---------------- CONFIGURATION ----------------

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Minimum similarity required to return an FAQ answer
ANSWER_THRESHOLD = 0.50

# Minimum similarity required to show a suggested FAQ
SUGGESTION_THRESHOLD = 0.30

FALLBACK_MESSAGE = (
    "I'm sorry, I couldn't find a reliable answer to your question. "
    "Could you rephrase it or contact our support team?"
)


# ---------------- SEMANTIC FAQ ENGINE ----------------

class SemanticFAQEngine:

    def __init__(self):
        print("Loading Sentence Transformer model...")

        # Load the NLP model once
        self.model = SentenceTransformer(MODEL_NAME)

        self.faqs = []
        self.faq_embeddings = None

        print("Semantic NLP model loaded successfully!")

    # Prepare FAQ data and generate embeddings
    def load_faqs(self, faqs):

        self.faqs = []

        for faq in faqs:
            question = (
                faq["question"]
                if isinstance(faq, dict)
                else faq.question
            )

            self.faqs.append({
                "id": (
                    faq.get("id")
                    if isinstance(faq, dict)
                    else faq.id
                ),
                "question": question,
                "answer": (
                    faq.get("answer")
                    if isinstance(faq, dict)
                    else faq.answer
                ),
                "category": (
                    faq.get("category", "General")
                    if isinstance(faq, dict)
                    else faq.category
                )
            })

        if not self.faqs:
            self.faq_embeddings = None
            return

        questions = [faq["question"] for faq in self.faqs]

        self.faq_embeddings = self.model.encode(
            questions,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        print(f"Loaded {len(self.faqs)} FAQs successfully!")

    # Find the most similar FAQ questions
    def search(self, user_question, top_k=3):

        if self.faq_embeddings is None or len(self.faqs) == 0:
            return []

        query_embedding = self.model.encode(
            [user_question],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        # Normalized vectors allow dot product to calculate cosine similarity
        similarities = np.dot(
            self.faq_embeddings,
            query_embedding[0]
        )

        top_indices = np.argsort(similarities)[::-1][:top_k]

        results = []

        for index in top_indices:
            score = float(similarities[index])

            if score >= SUGGESTION_THRESHOLD:
                results.append({
                    **self.faqs[index],
                    "confidence": round(score, 4)
                })

        return results

    # Generate the chatbot response
    def get_response(self, user_question):

        user_question = user_question.strip()

        if not user_question:
            return {
                "success": False,
                "answer": "Please enter a question.",
                "confidence": 0.0,
                "matched": None,
                "suggestions": []
            }

        if self.faq_embeddings is None or len(self.faqs) == 0:
            return {
                "success": False,
                "answer": FALLBACK_MESSAGE,
                "confidence": 0.0,
                "matched": None,
                "suggestions": []
            }

        results = self.search(user_question, top_k=3)

        if not results:
            return {
                "success": False,
                "answer": FALLBACK_MESSAGE,
                "confidence": 0.0,
                "matched": None,
                "suggestions": []
            }

        best_match = results[0]
        confidence = best_match["confidence"]

        # Return the answer only when confidence is sufficient
        if confidence >= ANSWER_THRESHOLD:

            return {
                "success": True,
                "answer": best_match["answer"],
                "confidence": confidence,
                "matched": {
                    "id": best_match["id"],
                    "question": best_match["question"],
                    "category": best_match["category"]
                },
                "suggestions": results[1:]
            }

        # Low confidence: do not pretend the answer is correct
        return {
            "success": False,
            "answer": FALLBACK_MESSAGE,
            "confidence": confidence,
            "matched": None,
            "suggestions": results
        }
