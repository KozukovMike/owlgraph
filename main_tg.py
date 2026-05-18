import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from rdflib import Namespace
from typing import Dict

from ontology.load_ontology_graph import load_ontology_graph
from config import ONTOLOGY_DIR, NAMESPACE, TG_TOKEN
from ontology.get_graph import init_ontology_state
from app.tg.commands import router as commands_router
from app.tg.text_messages import router as messages_router
from app.tg.commands import get_mode, set_mode


dp = Dispatcher()
dp.include_router(commands_router)
dp.include_router(messages_router)


async def main():

    g = load_ontology_graph(ONTOLOGY_DIR)
    ex = Namespace(NAMESPACE)
    init_ontology_state(g, ex)

    bot = Bot(TG_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
