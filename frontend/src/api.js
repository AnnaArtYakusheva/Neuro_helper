export async function sendAssistantRequest({ query, mode }) {
  const response = await fetch('/api/assistant', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ query, mode }),
  });

  const data = await response.json();

  if (!response.ok) {
    const message = data?.detail?.error || data?.error || 'Не удалось получить ответ.';
    throw new Error(message);
  }

  return data;
}
