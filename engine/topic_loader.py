import json
import os


def load_topic(topic_path):
    if not os.path.exists(topic_path):
        raise FileNotFoundError(f"Topic file not found: {topic_path}")

    with open(topic_path, "r", encoding="utf-8") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            raise ValueError("Invalid JSON format.")

    validate_topic_data(data)

    return data["topic"], data["questions"]


def validate_topic_data(data):
    if "topic" not in data or "questions" not in data:
        raise ValueError("JSON must contain 'topic' and 'questions' fields.")

    if not isinstance(data["questions"], list):
        raise ValueError("'questions' must be a list.")

    for idx, q in enumerate(data["questions"], start=1):
        if "question" not in q:
            raise ValueError(f"Question {idx} missing 'question'.")
        if "options" not in q or not isinstance(q["options"], list):
            raise ValueError(f"Question {idx} must have an options list.")
        if "answer" not in q or not isinstance(q["answer"], int):
            raise ValueError(f"Question {idx} missing valid 'answer'.")
        if q["answer"] < 0 or q["answer"] >= len(q["options"]):
            raise ValueError(f"Question {idx} answer index out of range.")
