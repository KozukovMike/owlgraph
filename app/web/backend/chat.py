from fastapi import APIRouter, Request, HTTPException, Depends
from rdflib import Graph, Namespace


from .models.chat import ChatResponse, ChatRequest, ChatMessage
from llm.prompts import system_prompt_ontology
from llm.clients import client
from llm.requests import get_answer_from_llm_openai
from config import GPT_OSS_120_MODEL
from ontology.get_graph import get_graph, get_ex


router = APIRouter(prefix="/api", tags=["chat"])

@router.post("/chat", response_model=ChatResponse)
async def chat(
        req: ChatRequest,
        graph: Graph = Depends(get_graph),
        EX: Namespace = Depends(get_ex),
):

    print("dasnfkjansdfjjsjjsdj")
    print(req.message)
    print(req.mode)
    if req.mode == "RAG":
        return ChatResponse(answer="Not implemented: RAG")

    if req.mode == "GraphRAG":
        return ChatResponse(answer="Not implemented: GraphRAG")

    if req.mode == "OntologyRAG":
        query = await get_answer_from_llm_openai(
            client=client,
            system_prompt=system_prompt_ontology,
            model=GPT_OSS_120_MODEL,
            user_question=req.message
        )
        message = ""
        for row in graph.query(query):
            for item in row:
                message += str(item) + " "

        return ChatResponse(answer=message)

    raise HTTPException(status_code=400, detail="Unknown mode")
