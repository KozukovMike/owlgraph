from aiogram import Dispatcher, Router, F
from aiogram.filters import Command
from aiogram.types import Message
from typing import Dict

router = Router()

chat_mode: Dict[int, str] = {}  # chat_id -> "RAG" | "GraphRAG" | "OntologyRAG"


def set_mode(chat_id: int, mode: str) -> None:
    chat_mode[chat_id] = mode


def get_mode(chat_id: int) -> str:
    return chat_mode.get(chat_id, "OntologyRAG")

@router.message(Command("start"))
async def cmd_start(message: Message):
    set_mode(message.chat.id, "OntologyRAG")
    start_text = (
        "Режимы работы:\n"
        "• /rag — RAG\n"
        "• /graphrag — GraphRAG\n"
        "• /ontologyrag — OntologyRAG\n\n"
        "По умолчанию выбран OntologyRAG.\n"
        "Отправьте сообщение — я отвечу в выбранном режиме."
    )
    await message.answer(start_text)


@router.message(Command("rag"))
async def cmd_rag(message: Message):
    set_mode(message.chat.id, "RAG")
    await message.answer("Mode = RAG")


@router.message(Command("graphrag"))
async def cmd_graphrag(message: Message):
    set_mode(message.chat.id, "GraphRAG")
    await message.answer("Mode = GraphRAG")


@router.message(Command("ontologyrag"))
async def cmd_ontologyrag(message: Message):
    set_mode(message.chat.id, "OntologyRAG")
    await message.answer("Mode = OntologyRAG")

