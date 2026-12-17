import json
from prompts import build_prompt
from llm_client import chat

def process_input(text):
    prompt = build_prompt(text)
    answer = chat(prompt)
    return json.loads(answer)

if __name__ == '__main__':
    with open("texts.json", encoding="utf-8") as file:
        texts = json.load(file)

    results = []
    for text in texts:
        result = process_input(text)
        results.append(result)

        print("Summary: ", result["summary"])
        print("Key points:")
        for point in result["key_points"]:
            print("-", point)
        print("Response:", result["response"])
        print("-" * 40)

    with open("results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)

