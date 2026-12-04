from google import genai

with open('api_key.txt') as f:
    api_key = f.read().strip()

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model='gemini-3.5-flash-lite',
    contents='hi lol'
)

print(response.text)