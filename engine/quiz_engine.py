def run_quiz(topic_name, questions):
    print(f"\n Topic: {topic_name}")
    print(" Quiz started...\n")

    total_questions = len(questions)
    total_attempts = 0
    first_attempt_correct = 0

    for idx, q in enumerate(questions, start=1):
        print(f"\nQ{idx}: {q['question']}")

        for opt_idx, option in enumerate(q["options"], start=1):
            print(f"  {opt_idx}. {option}")

        first_try = True

        while True:
            user_answer = get_user_answer(len(q["options"]))
            total_attempts += 1

            correct_answer = q["answer"] + 1

            if user_answer == correct_answer:
                print(" Correct!")
                if first_try:
                    first_attempt_correct += 1
                break
            else:
                print(" Incorrect!")
                print(
                    f" Correct answer: {correct_answer}. "
                    f"{q['options'][q['answer']]}"
                )

                explanation = q.get("explanation")
                if explanation:
                    print(f" Explanation: {explanation}")

                print(" Please try again.\n")
                first_try = False

    print("\n Quiz Summary")
    print("=" * 30)
    print(f"Total Questions           : {total_questions}")
    print(f"Correct on First Attempt  : {first_attempt_correct}")
    print(f"Incorrect on First Attempt: {total_questions - first_attempt_correct}")
    print(f"Total Attempts            : {total_attempts}")
    print("\n Topic mastered successfully!\n")


def get_user_answer(option_count):
    while True:
        user_input = input("Your answer: ").strip()

        if not user_input.isdigit():
            print(" Please enter a number.")
            continue

        choice = int(user_input)

        if 1 <= choice <= option_count:
            return choice
        else:
            print(" Please choose a valid option number.")
