from google import genai
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
key_path = os.path.join(base_dir, "api_key.txt")

with open(key_path, encoding="utf-8") as f:
    api_key = f.read().strip()

client = genai.Client(api_key=api_key)


def ai_generate(prompt):
    reply = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return reply.text


if __name__ == "__main__":
    print(ai_generate("hello"))
