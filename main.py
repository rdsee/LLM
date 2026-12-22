import json
import logging
import sys
import time
from openai import APIError
from pipeline import run_pipeline, fallback_result

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
)


def process_text(text):
    print("=" * 60)
    print("Текст:", text)
    try:
        return run_pipeline(text)
    except (ValueError, APIError) as error:
        print("Не получилось обработать, отдаю запасной ответ:", error)
        logging.error(f"Запасной ответ, причина: {error}")
        return fallback_result(text)


def run_demo():
    with open("demo/texts.json", encoding="utf-8") as file:
        texts = json.load(file)

    results = []
    for text in texts:
        results.append(process_text(text))
        time.sleep(5)

    with open("demo/results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        result = process_text(sys.argv[1])
        print(json.dumps(result, ensure_ascii=False, indent=4))
    else:
        run_demo()
