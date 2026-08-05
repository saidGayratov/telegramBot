import asyncio
import logging
import os
from dotenv import load_dotenv
from gtts import gTTS
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import BotCommand, FSInputFile
from aiohttp import web

load_dotenv()
logging.basicConfig(level=logging.INFO)

API_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


# Render port xatoligi bermasligi uchun server
async def handle(request):
    return web.Response(text="Bot ishlomoqda!")

async def start_dummy_server():
    app = web.Application()
    app.router.add_get('/', handle)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()


async def setup_commands():
    commands = [
        BotCommand(command="start", description="Botni ishga tushirish"),
        BotCommand(command="rasm", description="Rasm olish"),
        BotCommand(command="ovoz", description="Matnni ovozga o'girish"),
    ]
    await bot.set_my_commands(commands)


@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.reply("Salom! Men yangi va muammosiz ishlaydigan ovozli botman.")


@dp.message(Command("rasm"))
async def send_photo_cmd(message: types.Message):
    photo_url = "https://picsum.photos/800/600"
    await message.answer_photo(photo=photo_url, caption="Mana siz so'ragan rasm!")


@dp.message(Command("ovoz"))
async def voice_info(message: types.Message):
    await message.reply("Menga istalgan matn yozing, men uni sizga ovozli xabar qilib beraman!")


@dp.message(F.text)
async def convert_text_to_speech(message: types.Message):
    audio_file = f"voice_{message.message_id}.mp3"

    tts = gTTS(text=message.text, lang='tr')
    tts.save(audio_file)

    voice_input = FSInputFile(audio_file)
    await message.answer_voice(voice=voice_input, caption="🎙 Sizning xabaringiz")

    if os.path.exists(audio_file):
        os.remove(audio_file)


async def main():
    await start_dummy_server()
    await setup_commands()
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
