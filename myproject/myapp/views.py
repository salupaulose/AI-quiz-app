import json
from django.http import HttpResponse
from django.shortcuts import render
import google.generativeai as genai
GEMINI_API_KEY="AIzaSyDpN7oit0SZJiYBHpv6ZIrLCnDrXr4ktFo"
genai.configure(api_key=GEMINI_API_KEY)

def home(request):
    if request.method == 'POST':
        topic = request.POST['topic']
        prompt = f"""
        Generate 5 multiple choice questions about {topic}.

        Return ONLY valid JSON.

        [
          {{
            "question":"What is Python?",
            "option_a":"Database",
            "option_b":"Programming Language",
            "option_c":"Browser",
            "option_d":"Operating System",
            "answer":"B"
          }}
        ]
        """
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)

        response_text = response.text
        print(response_text)
        if response_text.startswith("```json"):
            response_text=response_text.replace("```json","").replace("```","")
        questions=json.loads((response_text))
        request.session['questions']=questions
        print (type(questions))
        print(questions)

        return render(
            request, 'result.html', {
                'topic': topic,
                'questions':questions  })
    return render(request,'home.html')
def score(request):

    questions = request.session.get('questions', [])

    score = 0

    for i, q in enumerate(questions, start=1):

        user_answer = request.POST.get(f"q{i}")

        if user_answer == q['answer']:
            score += 1

    return render(
        request,
        'score.html',
        {
            'score': score,
            'total': len(questions)
        }
    )