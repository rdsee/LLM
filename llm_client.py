import os
from dotenv import load_dotenv
from openai import OpenAI

base_url = 'https://generativelanguage.googleapis.com/v1beta/openai/'
model = 'gemini-3.5-flash-lite'

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = OpenAI(api_key=api_key, base_url=base_url, max_retries=5)

def chat(system_prompt, user_prompt, response_format="text"):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        response_format={"type": response_format}
    )

    answer = response.choices[0].message.content
    if not answer:
        raise ValueError("Модель вернула пустой ответ")
    return answer