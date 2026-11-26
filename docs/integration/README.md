# Integration Guide

Connect your frontend to EdgeMind API.

## Quick Start

```javascript
const response = await fetch('https://your-edgemind-host/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    messages: [{ role: 'user', content: 'Hello!' }]
  })
});

const data = await response.json();
console.log(data.reply);
```

## Available Integrations

### 📱 [Vercel + Next.js](./vercel-nextjs.md)
Complete guide for integrating with Next.js apps deployed on Vercel.
**Use this if:** Your portfolio is built with Next.js (like mdimranhs.vercel.app)

### ⚛️ [React Component](./react-example.jsx)
Ready-to-use React component with chat UI, streaming, and session management.
**Use this if:** You want a drop-in chat widget

### 🔧 [JavaScript Client](./client-example.js)
Production-ready client with retry logic, streaming, and timeout handling.
**Use this if:** You need low-level control or vanilla JavaScript

## Core Concepts

### 1. **Conversation history**

By default (`MEMORY_BACKEND=none`) the API is stateless: send the recent turns with every request. `session_id` is ignored unless SQLite history is enabled.

```javascript
const messages = [
  { role: 'user', content: 'Who is Imran?' },
  { role: 'assistant', content: 'Imran is a software engineer.' },
  { role: 'user', content: 'What has he built?' },
];

fetch('/chat', {
  body: JSON.stringify({ messages })
});
```

With `MEMORY_BACKEND=sqlite`, pass an unguessable per-user `session_id` and send only the newest user turn. The server then loads prior turns from SQLite. `session_id` is not an authentication boundary.

### 2. **Streaming for Better UX**
```javascript
// Enable streaming to show tokens as they arrive
const response = await fetch('/chat', {
  body: JSON.stringify({
    messages: [...],
    stream: true  // Returns Server-Sent Events
  })
});

// Read SSE frames (see client-example.js for a complete parser)
const reader = response.body.getReader();
const decoder = new TextDecoder();
let buffer = '';

while (true) {
  const { done, value } = await reader.read();
  buffer += decoder.decode(value || new Uint8Array(), { stream: !done });
  const events = buffer.split('\n\n');
  buffer = events.pop() || '';

  for (const event of events) {
    const line = event.split('\n').find(l => l.startsWith('data: '));
    if (!line) continue;
    const data = line.slice(6);
    if (data === '[DONE]') break;
    const payload = JSON.parse(data);
    if (payload.error) throw new Error(payload.error.message);
    process.stdout.write(payload.choices[0].delta.content ?? '');
  }
  if (done) break;
}
```

## Environment Variables

```bash
# Frontend .env.local
NEXT_PUBLIC_API_URL=https://your-edgemind-host
```

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/chat` | POST | Send messages, get AI responses |
| `/health` | GET | Check API health |
| `/docs` | GET | Interactive API documentation |
| `/` | GET | Root health check |

See [API Reference](../api.md) for detailed specs.

## Examples by Framework

- **Next.js App Router:** [vercel-nextjs.md](./vercel-nextjs.md)
- **React (any setup):** [react-example.jsx](./react-example.jsx)
- **Vanilla JS:** [client-example.js](./client-example.js)
- **Vue/Svelte:** Use the vanilla JS client as reference

## Best Practices

### ✅ Do
- Use streaming for better perceived performance
- Implement retry logic for transient failures
- Show user feedback during loading
- Send the most recent turns with each request (the API is stateless by default)
- Use unguessable session IDs if you enable `MEMORY_BACKEND=sqlite`
- Handle errors gracefully

### ❌ Don't
- Store API responses in state without error handling
- Assume the backend remembers the conversation by default
- Treat `session_id` as authentication
- Expose API URL directly in client (use Next.js API routes as proxy)

## Troubleshooting

### API not responding (>30s)
**Cause:** Model cold start or provider overload
**Fix:** Implement retry logic with exponential backoff

### CORS errors
**Cause:** Backend CORS not configured for your domain
**Fix:** Add your domain to backend CORS settings (or use Next.js API route as proxy)

### Conversation not persisting
**Cause:** `MEMORY_BACKEND=none` (the default) keeps the API stateless
**Fix:** Keep conversation history in your client and send recent turns, or enable `MEMORY_BACKEND=sqlite` with persistent storage and send a stable, unguessable `session_id`

## Need Help?

- [API Documentation](../api.md)
- [Architecture Overview](../architecture.md)
- [Deployment Guide](../deployment.md)
