import { useState } from 'react';

import { sendAssistantRequest } from './api.js';

const modes = [
  { value: 'plan', label: 'План' },
  { value: 'checklist', label: 'Чек-лист' },
  { value: 'ideas', label: 'Идеи' },
  { value: 'explain', label: 'Объяснение' },
];

function App() {
  const [mode, setMode] = useState('plan');
  const [query, setQuery] = useState('');
  const [answer, setAnswer] = useState('');
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const canSubmit = query.trim().length > 0 && !isLoading;

  async function handleSubmit() {
    if (!canSubmit) {
      return;
    }

    setIsLoading(true);
    setError('');
    setAnswer('');

    try {
      const data = await sendAssistantRequest({ query: query.trim(), mode });
      setAnswer(data.answer);
    } catch (err) {
      setError(err.message || 'Произошла ошибка.');
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="page">
      <section className="card" aria-labelledby="app-title">
        <header className="header">
          <h1 id="app-title">Нейропомощник</h1>
          <p>Помогает составлять планы, чек-листы, идеи и простые объяснения.</p>
        </header>

        <div className="form">
          <label className="field">
            <span>Режим</span>
            <select value={mode} onChange={(event) => setMode(event.target.value)}>
              {modes.map((item) => (
                <option key={item.value} value={item.value}>
                  {item.label}
                </option>
              ))}
            </select>
          </label>

          <label className="field">
            <span>Задача</span>
            <textarea
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder='Опишите задачу. Например: "Составь план подготовки к собеседованию Python Junior"'
              rows={8}
            />
          </label>

          <button type="button" onClick={handleSubmit} disabled={!canSubmit}>
            {isLoading ? 'Отправляю...' : 'Отправить'}
          </button>
        </div>

        <section className="answer" aria-live="polite">
          {isLoading && <p className="muted">Генерирую ответ...</p>}
          {!isLoading && error && <p className="error">{error}</p>}
          {!isLoading && !error && answer && <div className="answerText">{answer}</div>}
          {!isLoading && !error && !answer && (
            <p className="muted">Здесь появится ответ помощника после отправки запроса.</p>
          )}
        </section>
      </section>
    </main>
  );
}

export default App;
