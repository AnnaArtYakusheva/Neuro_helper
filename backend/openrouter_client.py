import os

import requests

from prompts import build_system_prompt


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "google/gemini-2.0-flash-lite-001"


class OpenRouterError(Exception):
    pass


def generate_answer(query: str, mode: str) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise OpenRouterError("OPENROUTER_API_KEY не задан. Добавьте ключ в файл .env.")

    model = os.getenv("OPENROUTER_MODEL", DEFAULT_MODEL)
    system_prompt = build_system_prompt(mode)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8080",
        "X-Title": "Neuro Helper",
    }
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query},
        ],
        "temperature": 0.7,
    }

    try:
        response = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json=payload,
            timeout=60,
        )
    except requests.RequestException as exc:
        raise OpenRouterError("Не удалось подключиться к OpenRouter.") from exc

    if not response.ok:
        message = _extract_error_message(response)
        raise OpenRouterError(f"OpenRouter вернул ошибку: {message}")

    try:
        data = response.json()
        answer = data["choices"][0]["message"]["content"]
    except (ValueError, KeyError, IndexError, TypeError) as exc:
        raise OpenRouterError("OpenRouter вернул неожиданный формат ответа.") from exc

    if not isinstance(answer, str) or not answer.strip():
        raise OpenRouterError("OpenRouter вернул пустой ответ.")

    return answer.strip()


def _extract_error_message(response: requests.Response) -> str:
    try:
        data = response.json()
    except ValueError:
        return response.text[:300] or f"HTTP {response.status_code}"

    error = data.get("error")
    if isinstance(error, dict):
        return str(error.get("message") or error.get("code") or data)
    if isinstance(error, str):
        return error
    return f"HTTP {response.status_code}"
