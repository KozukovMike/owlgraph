from openai import OpenAI

from config import (
  GPT_OSS_120_KEY, BASE_URL
)

client = OpenAI(base_url=BASE_URL, api_key=GPT_OSS_120_KEY)
