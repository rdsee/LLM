PROMPTS = {
    "basic": """
Ты помощник, который анализирует тексты.

Поля JSON:
{
  "summary": "краткое содержание, не длиннее 20 слов",
  "category": "тема текста одним словом",
  "sentiment": "positive, negative или neutral",
  "key_points": ["мысль 1", "мысль 2", "мысль 3"],
  "final_answer": "короткий ответ автору текста в 10 слов"
}
"""
}

def build_prompt(text):
    return f"""
    Проанализируй текст:
    {text}
    """


