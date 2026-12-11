questions = {"What does print() do?": "display output", "Which keyword starts a condition?": "if", "Which symbol starts a comment?": "#"}  # Dictionary of questions
score = 0  # Start score
for question, answer in questions.items():  # Visit each question and answer
    response = input(question + " ").lower().strip()  # Read and normalize answer
    if response == answer:  # Compare with correct answer
        print("Correct!")
        score = score + 1  # Increase score
    else:
        print("Correct answer:", answer)  # Show answer
print("Final score:", score, "out of", len(questions))  # Display score
