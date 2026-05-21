import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_gita_guidance(user_question, related_verses):

    verses_text = ""

    for verse in related_verses:

        hindi = ""

        if verse.get("rams") and verse["rams"].get("ht"):
            hindi = verse["rams"]["ht"]
        elif verse.get("tej") and verse["tej"].get("ht"):
            hindi = verse["tej"]["ht"]

        english = ""

        if verse.get("siva") and verse["siva"].get("et"):
            english = verse["siva"]["et"]
        elif verse.get("purohit") and verse["purohit"].get("et"):
            english = verse["purohit"]["et"]

        verses_text += f"""
Chapter {verse.get("chapter")}, Verse {verse.get("verse")}

Sanskrit:
{verse.get("slok")}

Hindi:
{hindi}

English:
{english}
"""

    prompt = f"""
You are a professional Bhagavad Gita life guidance assistant.

User question:
{user_question}

Use these Bhagavad Gita verses:
{verses_text}

Give answer in this format:

1. Short compassionate opening
2. What the Gita teaches
3. Practical guidance for real life
4. Relevant verses
5. One short reflection line

Tone:
- calm
- practical
- spiritual
- not preachy
- simple English
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You provide Bhagavad Gita-based practical life guidance."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=900
    )

    return response.choices[0].message.content
