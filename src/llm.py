import os
import time

from dotenv import load_dotenv
from openai import OpenAI, APIStatusError

load_dotenv()
_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["HOSTED_LLM_API_KEY"],
)
MODEL = os.environ["LLM_MODEL"]


def ask(prompt, system=None, json_mode=False, retries=5):
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    for attempt in range(retries):
        try:
            r = _client.chat.completions.create(
                model=MODEL, messages=messages, temperature=0
            )
            return r.choices[0].message.content
        except APIStatusError as e:
            if e.status_code in (429, 500, 502, 503) and attempt < retries - 1:
                wait = 5 * 2 ** attempt
                print(f"Error {e.status_code}, retrying in {wait}s")
                time.sleep(wait)
            else:
                raise