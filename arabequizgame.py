def run_quiz(questions):
    score = 0
    for question in questions:
        print(question["prompt"])
        answer = input("إجابتك: ")
        if answer.lower() == question["answer"].lower():
            print("صحيح!\n")
            score += 1
        else:
            print(f"خطأ! الإجابة الصحيحة هي: {question['answer']}\n")
    print(f"لقد حصلت على {score} من {len(questions)} نقاط.")

questions = [
    {"prompt": "ما هي عاصمة فرنسا؟\n(a) لندن\n(b) باريس\n(c) روما\n", "answer": "b"},
    {"prompt": "ما هو أكبر محيط على الأرض؟\n(a) المحيط الأطلسي\n(b) المحيط الهندي\n(c) المحيط الهادئ\n", "answer": "c"},
    {"prompt": "من اخترع المصباح الكهربائي؟\n(a) توماس إديسون\n(b) ألبرت أينشتاين\n(c) نيوتن\n", "answer": "a"},
]

run_quiz(questions)
