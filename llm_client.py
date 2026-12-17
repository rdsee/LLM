import os
from dotenv import load_dotenv
from openai import OpenAI


base_url = 'https://generativelanguage.googleapis.com/v1beta/openai/'
model = 'gemini-3.5-flash-lite'

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = OpenAI(api_key=api_key, base_url=base_url)

def chat(prompt):
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    while True:
        prompt = input("Text: ")
        if prompt == "exit":
            break
        print(f"Model response: {chat(prompt)}")
