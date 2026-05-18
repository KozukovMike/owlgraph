query_1_text = "Кто “знает Python” (через FastAPI/NumPy и т.п. по broaderSkill*)"
query_1 = """
PREFIX : <http://example.com/ontology/company#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?e ?ruLabel ?enLabel WHERE {
  ?e a :Employee ;
     :hasCompetency ?cr .
  ?cr :skill ?s .
  ?s (:broaderSkill)* :Python .

  OPTIONAL { ?e rdfs:label ?ruLabel FILTER(lang(?ruLabel)="ru") }
  OPTIONAL { ?e rdfs:label ?enLabel FILTER(lang(?enLabel)="en") }
}
"""

query_2_text = "Кто относится к MachineLearning (через библиотеки по broaderSkill*)"
query_2 = """
PREFIX : <http://example.com/ontology/company#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?e ?ruLabel ?enLabel WHERE {
  ?e a :Employee ;
     :hasCompetency ?cr .
  ?cr :skill ?s .
  ?s (:broaderSkill)* :MachineLearning .

  OPTIONAL { ?e rdfs:label ?ruLabel FILTER(lang(?ruLabel)="ru") }
  OPTIONAL { ?e rdfs:label ?enLabel FILTER(lang(?enLabel)="en") }
}
"""

query_3_text = "Кто относится к Backend (через Python/.NET/фреймворки по broaderSkill*)"
query_3 = """
PREFIX : <http://example.com/ontology/company#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?e ?ruLabel ?enLabel WHERE {
  ?e a :Employee ;
     :hasCompetency ?cr .
  ?cr :skill ?s .
  ?s (:broaderSkill)* :Backend .

  OPTIONAL { ?e rdfs:label ?ruLabel FILTER(lang(?ruLabel)="ru") }
  OPTIONAL { ?e rdfs:label ?enLabel FILTER(lang(?enLabel)="en") }
}
"""

query_4_text = "Кто на проекте CBT_AI_FraudML и при этом относится к MachineLearning (логика по broaderSkill*)"
query_4 = """
PREFIX : <http://example.com/ontology/company#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?e ?ruLabel ?enLabel WHERE {
  ?e a :Employee ;
     :hasAssignment ?a ;
     :hasCompetency ?cr .

  ?a :project :CBT_AI_FraudML .
  ?cr :skill ?s .
  ?s (:broaderSkill)* :MachineLearning .

  OPTIONAL { ?e rdfs:label ?ruLabel FILTER(lang(?ruLabel)="ru") }
  OPTIONAL { ?e rdfs:label ?enLabel FILTER(lang(?enLabel)="en") }
}
"""

query_5_text = "Кто работал с Konstantinov на одном проекте (через общий ?p)"
query_5 = """
PREFIX : <http://example.com/ontology/company#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?e ?ruLabel ?enLabel ?p WHERE {
  :Konstantinov :hasAssignment ?a1 .
  ?a1 :project ?p .

  ?e a :Employee ;
     :hasAssignment ?a2 .
  ?a2 :project ?p .

  FILTER(?e != :Konstantinov)

  OPTIONAL { ?e rdfs:label ?ruLabel FILTER(lang(?ruLabel)="ru") }
  OPTIONAL { ?e rdfs:label ?enLabel FILTER(lang(?enLabel)="en") }
}
"""

query_6_text = "Кто работал на CBT_AI_RAGPilot и (по иерархии) “знает Python”"
query_6 = """
PREFIX : <http://example.com/ontology/company#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?e ?ruLabel ?enLabel WHERE {
  ?e a :Employee ;
     :hasAssignment ?a ;
     :hasCompetency ?cr .

  ?a :project :CBT_AI_RAGPilot .
  ?cr :skill ?s .
  ?s (:broaderSkill)* :Python .

  OPTIONAL { ?e rdfs:label ?ruLabel FILTER(lang(?ruLabel)="ru") }
  OPTIONAL { ?e rdfs:label ?enLabel FILTER(lang(?enLabel)="en") }
}
"""

queries = {
    "texts": (
        query_1_text, query_2_text, query_3_text,
        query_4_text, query_5_text, query_6_text,
    ),
    "requests": (
        query_1, query_2, query_3,
        query_4, query_5, query_6,
    )
}

questions = [
    ("RU: Кто работает одновременно в CBT и BSU?",
     "EN: Who works in both CBT and BSU?"),

    ("RU: Кто работает над проектом CBT_AI_FraudML и относится к MachineLearning (с учётом иерархии навыков)?",
     "EN: Who works on CBT_AI_FraudML and belongs to MachineLearning (using the skill hierarchy)?"),

    ("RU: Кто работал на проекте CBT_AI_RAGPilot и “знает Python” через вывод (FastAPI/NumPy и т.п.)?",
     "EN: Who worked on CBT_AI_RAGPilot and “knows Python” via inference (FastAPI/NumPy etc.)?"),

    ("RU: Кто относится к Backend через иерархию навыков (например FastAPI→Python→Backend, ASP.NET Core→.NET→Backend)?",
     "EN: Who belongs to Backend via the skill hierarchy (e.g., FastAPI→Python→Backend, ASP.NET Core→.NET→Backend)?"),

    ("RU: Кто относится к MachineLearning через библиотеки (NumPy/Pandas/PyTorch и т.д.), даже если ML явно не указан?",
     "EN: Who belongs to MachineLearning via libraries (NumPy/Pandas/PyTorch etc.), even if ML is not stated directly?"),

    ("RU: Кто работал с Konstantinov на одном проекте (то есть имеет общий проект)?",
     "EN: Who worked with Konstantinov on the same project (i.e., shares a project)?"),

    ("RU: Кто был Backend на проекте CBT_AI_RAGPilot?",
     "EN: Who had the Backend role on CBT_AI_RAGPilot?"),

    ("RU: Кто был Frontend на проекте CBT_WEB_CustomerPortal?",
     "EN: Who had the Frontend role on CBT_WEB_CustomerPortal?"),

    ("RU: Кто участвует в проектах BSU_Physics_OpticsLab и при этом относится к Physics через иерархию навыков?",
     "EN: Who participates in BSU_Physics_OpticsLab and belongs to Physics via the skill hierarchy?"),

    ("RU: Сколько сотрудников относятся к MachineLearning (по выводу через иерархию навыков)?",
     "EN: How many employees belong to MachineLearning (inferred via the skill hierarchy)?"),
]
