"""Lab 6: Command-line AI assistant.
Set AI_API_KEY and AI_API_URL for your provider (OpenAI-compatible chat endpoint)."""
import os, requests
key = os.environ.get("AI_API_KEY")
url = os.environ.get("AI_API_URL", "https://api.openai.com/v1/chat/completions")
if not key:
    print("Set AI_API_KEY first: export AI_API_KEY=your-key"); raise SystemExit
question = input("Ask the AI: ")
r = requests.post(url, timeout=30,
    headers={"Authorization": f"Bearer {key}"},
    json={"model": os.environ.get("AI_MODEL", "gpt-4o-mini"),
          "messages": [{"role": "user", "content": question}]})
print(r.json()["choices"][0]["message"]["content"] if r.ok else f"Error {r.status_code}: {r.text}")
