import os
import sys

from engine.topic_loader import load_topic
from engine.quiz_engine import run_quiz

TOPICS_DIR = "topics"


def list_topics():
    if not os.path.exists(TOPICS_DIR):
        print(" Topics directory not found.")
        sys.exit(1)

    files = [f for f in os.listdir(TOPICS_DIR) if f.endswith(".json")]

    if not files:
        print(" No topic files found.")
        sys.exit(1)

    print("\n Available Topics:\n")
    for idx, file in enumerate(files, start=1):
        topic_name = file.replace(".json", "").replace("_", " ").title()
        print(f"{idx}. {topic_name}")

    return files


def choose_topic(files):
    try:
        choice = int(input("\nSelect a topic number: "))
        if choice < 1 or choice > len(files):
            raise ValueError
    except ValueError:
        print(" Invalid selection.")
        sys.exit(1)

    selected_file = files[choice - 1]
    return os.path.join(TOPICS_DIR, selected_file)


def main():
    print("===================================")
    print(" CyberTrain CLI – Security Learning")
    print("===================================")

    files = list_topics()
    topic_path = choose_topic(files)

    try:
        topic_name, questions = load_topic(topic_path)
    except Exception as e:
        print(f"\n Error loading topic: {e}")
        sys.exit(1)

    run_quiz(topic_name, questions)


if __name__ == "__main__":
    main()
