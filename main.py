
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Customer question structure
class CustomerQuestion(BaseModel):
    question: str

# Institute information (sample data)
institute_info = {
    "fee": "The course fee is ₹25,000.",
    "timing": "Classes are from 9 AM to 4 PM.",
    "course": "We offer Python, AI and Data Science courses."
}

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Business Assistant",
        "status": "Running successfully"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

# Customer enquiry endpoint
@app.post("/ask")
def ask_question(data: CustomerQuestion):

    question = data.question.lower()

    if "fee" in question:
        answer = institute_info["fee"]

    elif "timing" in question:
        answer = institute_info["timing"]

    elif "course" in question:
        answer = institute_info["course"]

    else:
        answer = "Sorry, please contact our institute for more information."

    return {
        "customer_question": data.question,
        "answer": answer
    }
