from fastapi import FastAPI
from screen_capture import capture_screen
from ocr import extract_text_from_frame
from context_store import ContextStore
from question_generator import generate_question
from evaluator import evaluate_answer

app = FastAPI()
context_store = ContextStore()

@app.get("/analyze_screen")
def analyze_screen():
    frame = capture_screen()
    text = extract_text_from_frame(frame)
    context_store.add("screen", text)
    return {"extracted_text": text}

@app.post("/ask_question")
def ask_question():
    context = context_store.get_full_context()
    question = generate_question(context)
    return {"question": question}

@app.post("/evaluate")
def evaluate(answer: str):
    context = context_store.get_full_context()
    feedback = evaluate_answer(context, answer)
    return {"evaluation": feedback}
