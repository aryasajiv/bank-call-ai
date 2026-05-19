from groq import Groq
from dotenv import load_dotenv
import os
import time

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def call_llm(messages, model="llama-3.1-8b-instant", retries=3):

    for attempt in range(retries):

        try:
            res = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0
            )

            return res.choices[0].message.content.strip()

        except Exception as e:
            print(f" LLM call failed (attempt {attempt+1}): {e}")
            time.sleep(4)

    return ""