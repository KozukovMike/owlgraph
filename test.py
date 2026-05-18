from rdflib import Graph, Namespace

from llm.help_files.queries import questions

from openai import OpenAI

from config import (
  GPT_OSS_120_KEY, GPT_OSS_120_MODEL, BASE_URL
)
from llm.prompts import system_prompt

client = OpenAI(base_url=BASE_URL, api_key=GPT_OSS_120_KEY)

g = Graph()

# загрузите вашу основную онтологию (schema)
g.parse("schema.ttl", format="turtle")  # или schema.owl / schema.rdf

# загрузите данные
g.parse("companies.ttl", format="turtle")
g.parse("departments.ttl", format="turtle")
g.parse("employees.ttl", format="turtle")
g.parse("skills.ttl", format="turtle")
g.parse("competencies.ttl", format="turtle")
g.parse("project_assignments.ttl", format="turtle")
g.parse("employee_assignments.ttl", format="turtle")

EX = Namespace("http://example.com/ontology/company#")

for question_ru, question_en in questions:
    print(question_ru)
    resp = client.chat.completions.create(
        model=GPT_OSS_120_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Question: {question_ru}"}
        ],
    )
    query = resp.choices[0].message.content.strip()
    for row in g.query(query):
        for item in row:
            print(item, end=", ")
    print()
