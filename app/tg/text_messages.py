from aiogram import Dispatcher, Router, F
from aiogram.filters import Command
from aiogram.types import Message
from typing import Dict

from llm.prompts import system_prompt_ontology
from llm.clients import client
from llm.requests import get_answer_from_llm_openai
from app.tg.commands import get_mode, set_mode
from config import GPT_OSS_120_MODEL
from ontology.get_graph import get_graph_bot


router = Router()


@router.message(F.text & ~F.text.startswith("/"))
async def handle_text(message: Message):

    mode = get_mode(message.chat.id)
    text = (message.text or "").strip()

    if not text:
        return

    query = await get_answer_from_llm_openai(
            client=client,
            system_prompt=system_prompt_ontology,
            model=GPT_OSS_120_MODEL,
            user_question=text
        )
    answer = ""
    graph = get_graph_bot()

    for row in graph.query(query):
        for item in row:
            answer += str(item) + " "

    await message.answer(f"Текущий режим: {mode}\n\nДля информации о режимах /start\n\nВаше сообщение: {text}\n\nОтвет - {answer}")


@router.message(F.text.startswith("/"))
async def unknown_command(message: Message):
    await message.answer("Неизвестная команда. Напишите /start для списка команд.")
