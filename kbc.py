questions = [
    {
        "question": "What is the capital of Canada?",
        "options": ["A. Toronto", "B. Vancouver", "C. Ottawa", "D. Montreal"],
        "answer": "C"
    },
    {
        "question": "Who wrote the play Romeo and Juliet?",
        "options": ["A. Charles Dickens", "B. William Shakespeare", "C. Jane Austen", "D. Mark Twain"],
        "answer": "B"
    },
    {
        "question": "What is the chemical symbol for gold?",
        "options": ["A. Ag", "B. Go", "C. Gd", "D. Au"],
        "answer": "D"
    },
    {
        "question": "How many continents are there on Earth?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "C"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Venus", "B. Jupiter", "C. Saturn", "D. Mars"],
        "answer": "D"
    },
    {
        "question": "In what year did World War II end?",
        "options": ["A. 1942", "B. 1945", "C. 1948", "D. 1950"],
        "answer": "B"
    },
    {
        "question": "What is the largest organ in the human body?",
        "options": ["A. Brain", "B. Liver", "C. Skin", "D. Heart"],
        "answer": "C"
    },
    {
        "question": "Which gas do plants absorb for photosynthesis?",
        "options": ["A. Oxygen", "B. Nitrogen", "C. Carbon Dioxide", "D. Hydrogen"],
        "answer": "C"
    },
    {
        "question": "Who painted the Mona Lisa?",
        "options": ["A. Pablo Picasso", "B. Michelangelo", "C. Vincent Van Gogh", "D. Leonardo da Vinci"],
        "answer": "D"
    },
    {
        "question": "What is the hardest natural substance on Earth?",
        "options": ["A. Iron", "B. Quartz", "C. Diamond", "D. Gold"],
        "answer": "C"
    }
]
score =0
money =0
for i , q in enumerate (questions , 1):
    print(f"/n Questions {i}:{q['question']}")
    for option in q["options"]:
        print(option)

    answer = input("Enter a answer A/B/C/D").strip().upper()
        
    if answer==q["answer"]:
            score+=1
            money +=1000
            print(f"Your answer is correct mate and you win {money} ")
            if 0<score<5 :
                score=5000;
    else :
        print("you lost ")
        print(f"Your lost and you have money {money}")
        break


print(f"Game over and you win {money} by giving correct answer of {score} questions ")
            