from aiogram import F, Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.enums import ParseMode


from app.generate import ai_generation
router = Router()


class Gen(StatesGroup):
    wait = State()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('ИИ запустился. Напишите ваш запрос.')

@router.message(Gen.wait)
async def stop_flood(message: Message):
    await message.answer('Идет генерация! Подождите 😊')

@router.message(F.text)
async def generating(message: Message, state: FSMContext):
    await state.set_state(Gen.wait)

    try:
        # Получаем историю переписки
        data = await state.get_data()
        history = data.get("history", [])
 
        history.append({
            "role": "user",
            "content": message.text
        })

        # Отправляем историю нейросети
        response = await ai_generation(history)

        # Добавляем ответ нейросети
        history.append({
            "role": "assistant",
            "content": response
        })

        history = history[-10:]

        await state.update_data(history= history)
        await message.answer(response)
    
    except Exception as e:
        print(f"Ошибка генерации: {e}")
        await message.answer("Произошла ошибка при генерации.")
    
    finally:
        # Сбрасываем состояние, но сохраняем историю
        await state.set_state(None)