from llm_client import chat
from prompts import build_answer_prompt, build_check_prompt, MEANING_PROMPT, CLASSIFY_PROMPT, FIELDS_PROMPT, ANSWER_PROMPTS, SELF_CHECK_PROMPT, FALLBACK_ANSWER, SHORTEN_PROMPT
from validation import Classification, Answer, SelfCheck
import logging

MAX_ANSWER_LENGTH = 600

def ask_json(system_prompt, user_prompt, schema):
    for attempt in range(2):
        try:
            answer = chat(system_prompt, user_prompt, response_format="json_object")
            return schema.model_validate_json(answer)
        except ValueError as error:
            logging.warning(f"Попытка {attempt + 1}, плохой ответ: {error}")
    raise ValueError("Модель дважды вернула плохой ответ")


def fallback_result(text):
    return {
        "text": text,
        "final_answer": FALLBACK_ANSWER,
        "is_fallback": True,
    }

def extract_meaning(text):
    return chat(MEANING_PROMPT, text)

def classify(meaning):
    return ask_json(CLASSIFY_PROMPT, meaning, Classification)

def build_fields(text, classification):
    user_prompt = f"Категория: {classification.category}\nТекст: {text}"
    return ask_json(FIELDS_PROMPT, user_prompt, Answer)

def generate_answer(text, meaning, classification, fields):
    answer_prompt = ANSWER_PROMPTS[classification.category]
    user_prompt = build_answer_prompt(text, meaning, classification, fields)
    answer = chat(answer_prompt, user_prompt)
    if len(answer) > MAX_ANSWER_LENGTH:
        logging.warning(f"Ответ слишком длинный ({len(answer)}), сокращаю")
        answer = chat(SHORTEN_PROMPT, answer)
    return answer

def self_check(text, final_answer):
    user_prompt = build_check_prompt(text, final_answer)
    return ask_json(SELF_CHECK_PROMPT, user_prompt, SelfCheck)


def run_pipeline(text):
    meaning = extract_meaning(text)
    print("[1/5] Суть:", meaning)
    logging.info(f"Шаг 1: суть {meaning}")

    classification = classify(meaning)
    print("[2/5] Категория:", classification.category, "| Intent:", classification.intent)
    logging.info(f"Шаг 2: категория {classification.category}")

    fields = build_fields(text, classification)
    print("[3/5] Summary:", fields.summary)
    print("      Sentiment:", fields.sentiment)
    print("      Key points:", fields.key_points)
    logging.info(f"Шаг 3: ключевые моменты {fields.summary}")


    answer = generate_answer(text, meaning, classification, fields)
    print("[4/5] Answer:", answer)
    logging.info(f"Шаг 4: ответ {answer}")


    check = self_check(text, answer)
    print("[5/5] Проверка пройдена:", check.is_ok)
    print("      Противоречия:", check.contradictions)
    print("      Потерянные детали:", check.missing_details)
    logging.info(f"Шаг 5: проверка пройдена {check.is_ok}")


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
