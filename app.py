from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
import requests
import json

app = Flask(__name__)
CORS(app)

# Questionnaire is defined here

questionnaire = [
    {
        "id": 1,
        "question": "How connected do you feel with your peers?",
        "options": ["Very connected", "Somewhat connected", "Slightly connected", "Not connected at all"]
    },
    {
        "id": 2,
        "question": "How often do you interact socially during breaks?",
        "options": ["Regularly, every break", "Occasionally, a few times a day", "Rarely, once or twice a day", "Almost never"]
    },
    {
        "id": 3,
        "question": "Do you feel included in group activities?",
        "options": ["Always included", "Sometimes included", "Rarely included", "Never included"]
    },
    {
        "id": 4,
        "question": "How comfortable are you initiating conversations?",
        "options": ["Freely start conversations in most situations", "Hesitate depending on situation", "Wait for others to start", "Avoid conversations"]
    },
    {
        "id": 5,
        "question": "How effective is your peer support network?",
        "options": ["Strong, reliable support", "Support occasionally", "A few peers to talk to", "Feel isolated and unsupported"]
    },
    {
        "id": 6,
        "question": "Do you participate in collaborative projects?",
        "options": ["Yes, regularly", "Occasionally", "Rarely", "Never"]
    },
    {
        "id": 7,
        "question": "How well do your friendships support you academically?",
        "options": ["Discuss studies and help often", "Help when asked", "Rarely talk academics", "No academic support"]
    },
    {
        "id": 8,
        "question": "How often do you share experiences with classmates?",
        "options": ["Frequently", "Sometimes", "Rarely", "Never"]
    },
    {
        "id": 9,
        "question": "Do you feel your opinions are valued by peers?",
        "options": ["Always feel heard", "Sometimes acknowledged", "Often ignored", "Never acknowledged"]
    },
    {
        "id": 10,
        "question": "How frequently do you engage in non-academic activities with peers?",
        "options": ["Daily or several times a week", "Once or twice a week", "Few times a month", "Almost never"]
    },
    {
        "id": 11,
        "question": "How frequently do you feel stressed or overwhelmed?",
        "options": ["Almost always", "Often", "Sometimes", "Rarely"]
    },
    {
        "id": 12,
        "question": "Do you find time for relaxation and mindfulness?",
        "options": ["Yes, daily", "Occasionally", "Rarely", "Never"]
    },
    {
        "id": 13,
        "question": "How often do you feel anxious during the school day?",
        "options": ["Constantly nervous", "Anxious during specific tasks", "Slight anxiousness", "Never anxious"]
    },
    {
        "id": 14,
        "question": "Do you feel comfortable discussing your emotional challenges?",
        "options": ["Very open", "Sometimes, depending on the person", "Only in crisis", "Not comfortable at all"]
    },
    {
        "id": 15,
        "question": "How well do you manage feelings of uncertainty?",
        "options": ["Stay calm and adapt quickly", "Take time but manage well", "Struggle initially", "Get overwhelmed easily"]
    },
    {
        "id": 16,
        "question": "How would you rate your overall mood during school hours?",
        "options": ["Mostly positive and cheerful", "Neutral or okay", "Frequently low or tired", "Often sad or upset"]
    },
    {
        "id": 17,
        "question": "Do you have access to mental health resources at school?",
        "options": ["Yes, and I know how", "Yes, but unsure", "Heard about them", "No awareness"]
    },
    {
        "id": 18,
        "question": "How effectively do you handle academic pressure?",
        "options": ["Stay organized and calm", "Manage but stressed", "Panic sometimes", "Break down under pressure"]
    },
    {
        "id": 19,
        "question": "How often do negative thoughts impact your schoolwork?",
        "options": ["Never", "Occasionally", "Frequently", "Always"]
    },
    {
        "id": 20,
        "question": "Do you feel supported by school staff regarding mental health?",
        "options": ["Very supported", "Somewhat supported", "Not sure who to approach", "Not supported"]
    },
    {
        "id": 21,
        "question": "How would you rate your overall physical health?",
        "options": ["Excellent", "Good", "Fair", "Poor"]
    },
    {
        "id": 22,
        "question": "How often do you engage in physical exercise?",
        "options": ["Daily", "2–3 times a week", "Occasionally", "Never"]
    },
    {
        "id": 23,
        "question": "Are you satisfied with your daily nutritional habits?",
        "options": ["Yes, I am very satisfied with how I eat daily", "I try to eat healthy but not always", "I’m aware of my poor nutrition but haven’t changed it", "No, I don’t care about my nutrition at all"]
    },
    {
        "id": 24,
        "question": "How many hours of sleep do you typically get?",
        "options": ["8+ hours", "6–8 hours", "4–6 hours", "Less than 4 hours"]
    },
    {
        "id": 25,
        "question": "Do you feel physically energized during the day?",
        "options": ["Yes, I always feel energized", "Yes, but only sometimes", "No, I rarely feel energetic", "No, I never feel energetic"]
    },
    {
        "id": 26,
        "question": "How often do you take breaks to stretch and move?",
        "options": ["Every hour", "Every few hours", "Once a day", "Don't take breaks"]
    },
    {
        "id": 27,
        "question": "Do you experience physical discomfort during long study sessions?",
        "options": ["Rarely", "Sometimes", "Often", "Always"]
    },
    {
        "id": 28,
        "question": "How effective is your routine in preventing physical fatigue?",
        "options": ["Very effective", "Somewhat effective", "Slightly effective", "Not effective"]
    },
    {
        "id": 29,
        "question": "Are you aware of the benefits of regular physical activity?",
        "options": ["Fully aware", "Mostly aware", "A little aware", "Not aware"]
    },
    {
        "id": 30,
        "question": "How often do you monitor your physical wellbeing?",
        "options": ["Regularly (weekly)", "Occasionally (monthly)", "Rarely", "Never"]
    },
    {
        "id": 31,
        "question": "How engaged do you feel during class discussions?",
        "options": ["Very engaged", "Somewhat engaged", "Slightly engaged", "Not engaged"]
    },
    {
        "id": 32,
        "question": "Do you feel the curriculum supports your learning needs?",
        "options": ["Strongly agree", "Agree", "Disagree", "Strongly disagree"]
    },
    {
        "id": 33,
        "question": "How comfortable are you asking questions in class?",
        "options": ["Very comfortable", "Somewhat comfortable", "Slightly comfortable", "Not comfortable"]
    },
    {
        "id": 34,
        "question": "Do you receive adequate feedback on your academic progress?",
        "options": ["Always", "Sometimes", "Rarely", "Never"]
    },
    {
        "id": 35,
        "question": "How often do you complete assignments promptly?",
        "options": ["Always", "Often", "Occasionally", "Rarely"]
    },
    {
        "id": 36,
        "question": "Do you feel challenged by your current coursework?",
        "options": ["Adequately challenged", "Somewhat challenged", "Not very challenged", "Not challenged at all"]
    },
    {
        "id": 37,
        "question": "How supportive is your teacher in addressing difficulties?",
        "options": ["Very supportive", "Somewhat supportive", "Minimally supportive", "Not supportive"]
    },
    {
        "id": 38,
        "question": "Do you feel your academic environment is inclusive?",
        "options": ["Always", "Sometimes", "Rarely", "Never"]
    },
    {
        "id": 39,
        "question": "How often do academic concerns affect your daily routine?",
        "options": ["Never", "Occasionally", "Frequently", "Always"]
    },
    {
        "id": 40,
        "question": "Do you feel your interests are reflected in your school activities?",
        "options": ["Always", "Sometimes", "Rarely", "Never"]
    },
    {
        "id": 41,
        "question": "How often do you set personal goals?",
        "options": ["Very often", "Occasionally", "Rarely", "Never"]
    },
    {
        "id": 42,
        "question": "Do you feel you are growing academically and personally?",
        "options": ["Strongly agree", "Agree", "Disagree", "Strongly disagree"]
    },
    {
        "id": 43,
        "question": "How comfortable are you with self-reflection?",
        "options": ["Very comfortable", "Somewhat comfortable", "Uncomfortable", "Very uncomfortable"]
    },
    {
        "id": 44,
        "question": "Do you proactively seek feedback for self-improvement?",
        "options": ["Frequently", "Occasionally", "Rarely", "Never"]
    },
    {
        "id": 45,
        "question": "How often do you evaluate your successes and setbacks?",
        "options": ["Always", "Sometimes", "Rarely", "Never"]
    },
    {
        "id": 46,
        "question": "Do you feel confident in navigating life changes?",
        "options": ["Very confident", "Somewhat confident", "Slightly anxious", "Very anxious"]
    },
    {
        "id": 47,
        "question": "How motivated are you to overcome personal challenges?",
        "options": ["Highly motivated", "Moderately motivated", "Slightly motivated", "Not motivated"]
    },
    {
        "id": 48,
        "question": "Do you maintain a balance between personal and academic life?",
        "options": ["Always", "Sometimes", "Rarely", "Never"]
    },
    {
        "id": 49,
        "question": "How often do you recognize your personal achievements?",
        "options": ["Always", "Sometimes", "Rarely", "Never"]
    },
    {
        "id": 50,
        "question": "Do you seek opportunities for personal growth outside academics?",
        "options": ["Frequently", "Occasionally", "Rarely", "Never"]
    }
]

# Define category_map with both core and selective indices (adjusted for 0-based indexing)
category_map = {
    "Emotional": [i-1 for i in list(range(11, 21)) + [1, 3, 4, 5, 10, 27]],
    "Personal": [i-1 for i in list(range(41, 51)) + [21, 22, 23, 24, 25, 26, 28, 30]],
    "Professional/Academic": [i-1 for i in list(range(31, 41)) + [21, 22, 24, 25, 26, 28, 29]],
    "Social": [i-1 for i in list(range(1, 11))]
}

scoring_rubric_personality = {
    (180, 200): {"Personality Type": "Visionary, Strategist, Achiever", "Category": "Exceptionally High-Functioning", "Description": "Inspiring leadership, focused mindset, emotionally stable, highly capable"},
    (165, 179): {"Personality Type": "Idealist, Autonomous Personality, Realist", "Category": "High-Functioning", "Description": "Logical Thinkers, independent, morally grounded, emotionally balanced"},
    (150, 164): {"Personality Type": "Gentle Giant, Empath, Mellow Observer", "Category": "Warm-Balanced Personality", "Description": "Peaceful, sensitive, emotionally kind, reliable and stable"},
    (135, 149): {"Personality Type": "Introverted Thinker, Reserved Analyst", "Category": "Neutral / Balanced", "Description": "Quiet deep thinkers, calm, neither overly emotional nor impulsive"},
    (120, 134): {"Personality Type": "Anxious PD, Obsessive-Compulsive PD, Paranoid PD", "Category": "Mild Personality Challenges", "Description": "Overthinking, perfectionism, hyper-alertness may struggle in stress"},
    (100, 119): {"Personality Type": "Borderline PD", "Category": "Emotional Dysregulation Disorders", "Description": "Intense emotional highs/lows, dramatic or self-centered behaviors"},
    (80, 99):   {"Personality Type": "Histrionic PD, Narcissistic PD", "Category": "Manipulative/Destructive disorders", "Description": "Dishonesty, emotional detachment, disregard for rules or empathy"},
    (60, 79):   {"Personality Type": "Antisocial PD, Machiavellian PD", "Category": "Severe Personality Dysfunction", "Description": "Highly unstable or dangerous behavior traits, possibly overlapping disorders"},
    (0, 59):    {"Personality Type": "Critical Psychological Concern", "Category": "Crisis/Immediate Intervention Needed", "Description": "Severe breakdown in emotional and cognitive functioning; urgent therapy or evaluation required"}
}

def get_overall_personality(overall_score):
    for score_range, info in scoring_rubric_personality.items():
        if score_range[0] <= overall_score <= score_range[1]:
            return info
    return {"Personality Type": "N/A", "Category": "N/A", "Description": "N/A"}

@app.route("/api/questionnaire", methods=["GET"])
def get_questionnaire():
    return jsonify(questionnaire)

@app.route("/api/evaluate", methods=["POST"])
def evaluate():
    data = request.json
    answers = data.get("answers", [])
    category_scores = {cat: 0 for cat in category_map}
    total_score = 0
    for cat, idxs in category_map.items():
        for idx in idxs:
            if idx < len(answers) and answers[idx]:
                options = questionnaire[idx]["options"]
                try:
                    option_index = options.index(answers[idx])
                    score = 4 - option_index if 0 <= option_index <= 3 else 0
                    category_scores[cat] += score
                    total_score += score
                except ValueError:
                    pass

    personality_info = get_overall_personality(total_score)

    result_lines = [
        "Rubric Personality:",
        f"- Type: {personality_info.get('Personality Type', 'N/A')}",
        f"- Category: {personality_info.get('Category', 'N/A')}",
        f"- Description: {personality_info.get('Description', 'N/A')}",
        "",
        "Category Scores and Interpretations:"
    ]
    low_categories = []
    for cat, score in category_scores.items():
        info = interpret_category_score(score)
        result_lines.append(f"- {cat} Score: {score}")
        result_lines.append(f"  Level: {info['Level']}")
        result_lines.append(f"  Interpretation: {info['Interpretation']}")
        if info['Level'] == "Low":
            low_categories.append(cat)
    if low_categories:
        result_lines.append(f"Recommendation: Based on low scores in the {', '.join(low_categories)} areas, it is highly recommended to consult a psychiatrist or mental health professional.")
    else:
        result_lines.append("Recommendation: No immediate psychiatric referral needed based on current scores.")

    prompt = "\n".join(result_lines)

    # Mistral/OpenRouter API call
    encoded_url = "aHR0cHM6Ly9vcGVucm91dGVyLmFpL2FwaS92MS9jaGF0L2NvbXBsZXRpb25z"
    API_KEY = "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"
    url = base64.b64decode(encoded_url).decode('utf-8')
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "mistralai/devstral-small-2505:free",
        "messages": [
            {"role": "system", "content": "You are a psychologist. Suggest advice with strengths, weaknesses if any, and recommendations/advice based on rubrics in text format under 150 tokens, avoid using symbols and bold text (*text*)."},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 150,
        "temperature": 0.7
    }
    try:
        response = requests.post(url, json=data, headers=headers)
        json_response = response.json()
        fin_res = json_response['choices'][0]['message']['content']
    except Exception as e:
        fin_res = "LLM evaluation unavailable: " + str(e)

    result_lines.append("\nLLM Evaluation:")
    result_lines.append(fin_res)

    return jsonify({"evaluation": "\n".join(result_lines)})

def interpret_category_score(score):
    if score <= 20:
        return {"Level": "Low", "Interpretation": "Needs immediate attention"}
    elif score <= 39:
        return {"Level": "Moderate", "Interpretation": "Some concerns to monitor"}
    else:
        return {"Level": "High", "Interpretation": "Functioning well in this area"}

# ... scoring_rubric_personality, get_overall_personality, etc. ...

if __name__ == "__main__":
    app.run(debug=True)