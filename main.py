import json
import time

from validation import Answer
from pydantic import ValidationError
from openai import APIError
from prompts import build_prompt, PROMPTS, ANSWER_PROMPTS
from llm_client import chat

def process_input(text, prompt_name="basic"):
    system_prompt = PROMPTS[prompt_name]
    prompt = build_prompt(text)
    answer = chat(system_prompt, prompt, response_format="json_object")
    return Answer.model_validate_json(answer)

def generate_answer(text, category):
    answer_prompt = ANSWER_PROMPTS[category]
    return chat(answer_prompt, text)

if __name__ == '__main__':
    with open("texts.json", encoding="utf-8") as file:
        texts = json.load(file)

    results = []
    count = 0
    for text in texts:
        try:
            result = process_input(text, prompt_name="basic")
            final_answer = generate_answer(text, result.category)
        except ValidationError as error:
            print("Модель вернула ответ не по схеме:")
            print(error)
            print("-" * 40)
            continue
        except APIError as error:
            print("Ошибка API, текст пропущен:", error)
            print("-" * 40)
            continue


        row = result.model_dump()
        row["final_answer"] = final_answer
        results.append(row)


        print("Summary: ", result.summary)
        print("Category: ", result.category)

        print("Sentiment: ", result.sentiment)
        if result.sentiment == "negative":
            count += 1
            print(f"⚠ Негативный текст: ответить в первую очередь, количество негативных обращений - {count}")

        print("Key points:")
        for point in result.key_points:
            print("-", point)

        print("Intent:", result.intent)
        print("Answer:", final_answer)
        print("-" * 40)

        time.sleep(3)

    with open("results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

