import logging
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
import os

TOKEN = os.getenv("BOT_TOKEN")
logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()

def main_menu():
    buttons = [
        [KeyboardButton(text="🌲 Сценарии"), KeyboardButton(text="💰 Цены")],
        [KeyboardButton(text="📅 Забронировать"), KeyboardButton(text="🎫 Мой паспорт")]
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "🌲 *Северный Кайф*\n\nПрирода работает за бесплатно. Остальное — мы.\n\n👇 Что вас интересует?",
        reply_markup=main_menu(), parse_mode="Markdown"
    )

@dp.message(lambda m: m.text == "🌲 Сценарии")
async def scenarios(message: types.Message):
    await message.answer(
        "*Сценарии:*\n1. Дикая баня на закате — 5000 ₽\n2. Кино под звёздами — 7000 ₽\n3. Царь-баня — от 50000 ₽",
        parse_mode="Markdown"
    )

@dp.message(lambda m: m.text == "💰 Цены")
async def prices(message: types.Message):
    await message.answer(
        "*Тарифы:*\n🔹 Бери сам — от 3000 ₽\n🔹 Привезли и собрали — от 6000 ₽\n🔹 Полный кайф — от 10000 ₽",
        parse_mode="Markdown"
    )

@dp.message(lambda m: m.text == "📅 Забронировать")
async def booking(message: types.Message):
    await message.answer(
        "📝 *Как забронировать:*\n\nНапишите нам: @sever_cayf_support",
        parse_mode="Markdown"
    )

@dp.message(lambda m: m.text == "🎫 Мой паспорт")
async def passport(message: types.Message):
    await message.answer(
        "🎫 *Походный паспорт*\n\nУ вас пока нет штампов. Сделайте первую аренду, и мы откроем ваш личный кабинет!",
        parse_mode="Markdown"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
