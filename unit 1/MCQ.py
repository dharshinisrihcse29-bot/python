def quiz_app():
    questions = {
        "1. What is the capital of India?": {
            "options": {
                "A": "Mumbai",
                "B": "New Delhi",
                "C": "Chennai",
                "D": "Kolkata"
            },
            "answer": "B"
        },
        "2. Who developed Python programming language?": {
            "options": {
                "A": "Dennis Ritchie",
                "B":  "James Gosling",
                "C": "Guido van Rossum",
                "D": "Bjarne Stroustrup",
            },
            "answer": "C"
        },
        "3.Which programming language is known as the “mother of all languages”?":{
            "options": {
           "A": "C",
           "B": "Java",
           "C": "Python",
           "D": "Assembly",
           },
            "answer": "A"
        },
        "4.Which country has the largest population in the world?":{
            "options": {
           "A": "India",
           "B": "America",
           "C": "China",
           "D": "Africa",
           },
           "answer": "C"
        },
        "5.Which city is known as the “City of Love”?":{
            "options": {
            "A": "Japan",
            "B": "South korea",
            "C": "Dubai",
            "D": "Paris",
            },
            "answer": "D"
        }
    }

    score = 0

    print("\n----- Welcome to the GK Quiz App -----\n")

    for question, data in questions.items():
        print(question)
        for key, value in data["options"].items():
            print(f"  {key}. {value}")

        user_answer = input("Enter your answer (A/B/C/D): ").upper()

        if user_answer == data["answer"]:
            print("Correct! \n")
            score += 1
        else:
            print(f"Wrong correct answer is {data['answer']}\n")

    print("----- Quiz Completed -----")
    print(f"Your Score: {score}/{len(questions)}")

    if score == len(questions):
        print("Excellent!")
    elif score >= 3:
        print("Good job!")
    else:
        print("Better luck next time")

quiz_app()