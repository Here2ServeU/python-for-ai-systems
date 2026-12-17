"""Lesson 6.2: GET request to a public API (no key needed)."""
import requests
r = requests.get("https://api.github.com/repos/Here2ServeU/python-for-ai-systems", timeout=10)
print(r.status_code)
if r.ok:
    data = r.json()
    print(data["full_name"], "stars:", data["stargazers_count"])
