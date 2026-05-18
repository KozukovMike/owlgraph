from openai import OpenAI


async def get_answer_from_llm_openai(
        client: OpenAI,
        system_prompt: str,
        model: str,
        user_question: str
) -> str:
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Question: {user_question}"}
        ],
    )
    query = resp.choices[0].message.content.strip()
    return query
