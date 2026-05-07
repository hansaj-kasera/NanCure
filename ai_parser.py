from google import genai
import json
import re

client = genai.Client(api_key="AIzaSyD9IpPi6qCqrS1ngmxhzTTpcPnuFmlodJQ")


def fallback_parser(text):
    """
    Simple manual parser (backup if AI fails)
    """
    items = []

    parts = re.split(r"\+|and|,", text.lower())

    for part in parts:
        part = part.strip()

        if not part:
            continue

        words = part.split()

        if len(words) >= 2:
            quantity = " ".join(words[:-1])
            food = words[-1]
        else:
            quantity = "1"
            food = words[0]

        items.append({
            "food": food,
            "quantity": quantity
        })

    return items


def parse_food(text):
    prompt = f"""
    Convert this food into JSON.

    Input: {text}

    Return ONLY JSON:
    [
      {{"food": "egg", "quantity": "2 eggs"}},
      {{"food": "roti", "quantity": "1 roti"}}
    ]
    """

    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash-latest",
            contents=prompt
        )

        raw = response.text.strip()

        raw = raw.replace("```json", "").replace("```", "").strip()

        print("RAW AI:", raw)

        return json.loads(raw)

    except Exception as e:
        print("AI FAILED:", e)
        print("Using fallback parser")

        return fallback_parser(text)