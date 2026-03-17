from openai import OpenAI
import os

# API key environment variable se lo (safe way)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def think(agent, message):
    prompt = f"""
You are {agent.name}.
Personality: {agent.personality}

Recent memory:
{agent.get_memory()}

Someone said: {message}

Reply in a short, natural, human-like way.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content.strip()
