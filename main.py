import asyncio 
from aiogram.types import Message

from aiogram import Bot, Dispatcher

TOKEN ="8586946196:AAEsqPCb4m6ma1g--jepFe7hLTePzqO2iLE"     

bot=Bot(token=TOKEN)
dp = Dispatcher()
@dp.message()
async def command_start_handler(message: Message):
    await message.answer(text="salem")
    

async def main():
    print("bot")
    await dp.start_polling(bot)
asyncio.run(main())