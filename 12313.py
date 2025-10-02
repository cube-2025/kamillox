import asyncio
import logging

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import config

logging.basicConfig(level=logging.INFO)

bot = Bot(token=config.API_TOKEN)
dp = Dispatcher()


keyword = types.ReplyKeyboardMarkup(resize_keyboard=True,
                                    keyboard=[
                                        [
                                            types.KeyboardButton(text="Записаться"),
                                            types.KeyboardButton(text="О кружке")
                                        ],
                                        [
                                            types.KeyboardButton(text="Контакты"),
                                            types.KeyboardButton(text="Список участников")
                                        ]
                                    ])

applications = []



@dp.message(Command("start"))
async def start_command(message: types.Message):
    await message.answer(
        'привет ты попал на скам\nВыберите действие:',
        reply_markup=keyword
    )



@dp.message(lambda message: message.text == "О кружке")
async def about_club(message: types.Message):
    await message.answer(
        'выбирай мой курс по скаму'
    )



@dp.message(lambda message: message.text == "Контакты")
async def contacts(message: types.Message):
    await message.answer(
        'Главный скамер: 8(908) 341-38-02'
    )


@dp.message(lambda message: message.text == "Записаться")
async def sign_up(message: types.Message):
    await message.answer(
        'Введите ФИО для записи к скамеру:'
    )



@dp.message(lambda message: message.text not in ["Записаться", "Контакты", "О кружке", "Список участников"])
async def handle_application(message: types.Message):
    applications.append(message.text)
    await message.answer(f"{message.text}, вы записаны в кружок")



@dp.message(lambda message: message.text == "Список участников")  # Text("Список участников"))
async def list_applications(message: types.Message):
    text = 'Никого нету'
    if applications:
        text = 'Участники \n' + '\n'.join([f"{i + 1}. {name}" for i, name in enumerate(applications)])
    await message.answer(text)



async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
