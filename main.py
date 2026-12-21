import json
import time
from pydantic import ValidationError
from openai import APIError
from pipeline import run_pipeline


if __name__ == '__main__':
    with open("texts.json", encoding="utf-8") as file:
        texts = json.load(file)

    results = []
    for text in texts:
        print("=" * 60)
        print("Текст:", text)

        try:
            result = run_pipeline(text)
        except ValidationError as error:
            print("Модель вернула ответ не по схеме:", error)
            continue
        except APIError as error:
            print("Ошибка API, текст пропущен:", error)
            continue

        results.append(result)
        time.sleep(5)

    with open("results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

