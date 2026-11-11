from openai import AsyncOpenAI
from config import AI_TOKEN

client = AsyncOpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key= AI_TOKEN,
)

# Обращение к ИИ
async def ai_generation(history: list[dict]):
  messages=[
    {
      "role": "system",
      "content": """
      Ты русскоязычный помощник.
      Правила:
      1. Исправляй мои опечатки.
      2. Пиши грамотно и понятно.
      3. Учитывай предыдущие сообщения пользователя.
      4. Помни контекст текущего разговора.
      5. Если пользователь использует местоимения,
      6. определяй их значение по истории переписки.
      7. Не используй Markdown.
      8. Не используй таблицы.
      9. Не используй обратные слеши.
      10. Разделяй длинный текст на абзацы, вместо * и #.
      11. Не выдумывай информацию.
      """
    }
  ]
  messages.extend(history)       
  response = await client.chat.completions.create(
    model="liquid/lfm-3-1.7b:free",
    messages=messages,
    extra_body={
      "reasoning": {
      "enabled": True
      }
    }
  )

  answer = response.choices[0].message.content

  return answer or "Не удалось получить ответ."