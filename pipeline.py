from llm_client import chat
from prompts import build_answer_prompt, build_check_prompt, MEANING_PROMPT, CLASSIFY_PROMPT, FIELDS_PROMPT, ANSWER_PROMPTS, SELF_CHECK_PROMPT
from validation import Classification, Answer, SelfCheck


def extract_meaning(text):
    return chat(MEANING_PROMPT, text)

def classify(meaning):
    answer = chat(CLASSIFY_PROMPT, meaning, response_format="json_object")
    return Classification.model_validate_json(answer)

def build_fields(text, classification):
    user_prompt = f"Категория: {classification.category}\nТекст: {text}"
    answer = chat(FIELDS_PROMPT, user_prompt, response_format="json_object")
    return Answer.model_validate_json(answer)

def generate_answer(text, meaning, classification, fields):
    answer_prompt = ANSWER_PROMPTS[classification.category]
    user_prompt = build_answer_prompt(text, meaning, classification, fields)
    return chat(answer_prompt, user_prompt)

def self_check(text, final_answer):
    user_prompt = build_check_prompt(text, final_answer)
    answer = chat(SELF_CHECK_PROMPT, user_prompt, response_format="json_object")
    return SelfCheck.model_validate_json(answer)

def run_pipeline(text):
    meaning = extract_meaning(text)
    print("[1/5] Суть:", meaning)

    classification = classify(meaning)
    print("[2/5] Категория:", classification.category, "| Intent:", classification.intent)

    fields = build_fields(text, classification)
    print("[3/5] Summary:", fields.summary)
    print("      Sentiment:", fields.sentiment)
    print("      Key points:", fields.key_points)

    answer = generate_answer(text, meaning, classification, fields)
    print("[4/5] Answer:", answer)

    check = self_check(text, answer)
    print("[5/5] Проверка пройдена:", check.is_ok)
    print("      Противоречия:", check.contradictions)
    print("      Потерянные детали:", check.missing_details)

    return {
        "text": text,
        "meaning": meaning,
        "category": classification.category,
        "intent": classification.intent,
        "summary": fields.summary,
        "sentiment": fields.sentiment,
        "key_points": fields.key_points,
        "final_answer": answer,
        "self_check": check.model_dump(),
    }
