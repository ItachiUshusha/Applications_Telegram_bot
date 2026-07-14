from aiogram import F, Bot, Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.types import InputMediaPhoto, ReplyKeyboardRemove
from config import IT_GROUP_ID

import re
PHONE_REGEX = re.compile(r"^\+?\d[\d\s\-()]{8,}$")

import app.keyboard as kb

class Application(StatesGroup):
    phone = State()
    department = State()
    comment = State()
    photos = State()

router = Router()

async def ask_phone_confirmation(message: Message, state: State, phone: str):
    await state.update_data(phone=phone)
    await message.answer(f'Вы указали номер:\n\n📞 <b>{phone}</b>\n\nВсё верно?',
                         reply_markup=kb.approve_kb,
                         parse_mode="HTML")
    
@router.callback_query(F.data == "approve")
async def phone_approve(call: CallbackQuery, state: FSMContext):
    await call.answer()
    await state.set_state(Application.department)
    await call.message.answer("Выберите отдел", reply_markup=kb.department)

@router.callback_query(F.data == "edit")
async def phone_approve(call: CallbackQuery, state: FSMContext):
    await call.answer()
    await state.set_state(Application.phone)
    await call.message.answer(
        "Пожалуйста, отправьте ваш номер телефона\n\n"
        "Можете выбрать пункт в меню или написать текстом",
        reply_markup=kb.phone_kb
    )

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Привет! это бот для составления заявок по инцидентам.\n\n'
                         "Чтобы составить заявку <b>нажмите кнопку ниже</b>.", reply_markup=kb.main, parse_mode='HTML')
    
@router.message(F.text == "❌ Отмена")
async def cancel_by_text(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("❌ Заявка отменена", reply_markup=kb.main)

@router.callback_query(F.data == "apply")
async def post_help_first(call: CallbackQuery, state: FSMContext):
    await call.answer()
    await state.set_state(Application.phone)
    await call.message.answer(
        "Пожалуйста, отправьте ваш номер телефона\n\n"
        "Можете выбрать пункт в меню или написать текстом",
        reply_markup=kb.phone_kb
    )

@router.message(Application.phone, F.contact)
async def get_phone(message: Message, state: FSMContext):
    phone = message.contact.phone_number
    await state.update_data(phone=phone)
    await state.set_state(Application.department)
    await message.answer(
        "Номер принят ✅",
        reply_markup=kb.cancel_kb
    )
    await message.answer("Выберите вид задачи:", reply_markup=kb.department)

@router.message(Application.phone, F.text)
async def get_text_phone(message:Message, state:FSMContext):
    text = message.text.strip()

    if not PHONE_REGEX.match(text):
        await message.answer(
            "❌ Пожалуйста, введите корректный номер телефона\n\n"
            "Пример: +79991234567"
        )
        return

    await message.answer(
        "Номер принят ✅",
        reply_markup=kb.cancel_kb
    )

    await ask_phone_confirmation(message, state, text)


@router.callback_query(Application.department)
async def department_choose(call: CallbackQuery, state: FSMContext):
    await call.answer()
    department_id = call.data
    await state.update_data(department=department_id)
    await state.set_state(Application.photos)
    await call.message.answer('Напишите комментарий и приложите фото к заявке.\n'
                              "Когда будете готовы нажмите кнопку ✅ Готово", reply_markup=kb.done_kb)

@router.message(Application.photos, F.photo)
async def get_photo(message:Message, state: FSMContext):
    photos = (await state.get_data()).get("photos", [])

    photo = message.photo[-1]
    photos.append(photo.file_id)

    await state.update_data(photos=photos)

@router.message(Application.photos, F.text & ~F.text.startswith("✅"))
async def get_comment(message:Message, state: FSMContext):
    await state.update_data(comment=message.text)

@router.message(Application.photos, F.text == "✅ Готово")
async def finish_application(message: Message, state: FSMContext, bot: Bot):
    data = await state.get_data()

    text = (
        "Новая заявка\n\n"
        f"Телефон: {data.get('phone')}\n"
        f"Имя профиля: {message.from_user.username}\n"
        f"Вид задачи: {data.get('department')}\n\n"
        f"Описание:\n{data.get('comment', '—')}"
    )

    photos = data.get("photos", [])

    if photos:
        media = [
            InputMediaPhoto(
                media=photo_id,
                caption=text if i == 0 else None
            )
            for i, photo_id in enumerate(photos)
        ]
        await bot.send_media_group(chat_id=IT_GROUP_ID, media=media)
    else:
        await bot.send_message(chat_id=IT_GROUP_ID, text=text)

    await message.answer("Заявка отправлена ✅", reply_markup_remove=ReplyKeyboardRemove())
    await state.clear()
    await message.answer('Привет! это бот для составления заявок по инцидентам.\n'
                         "Чтобы составить заявку нажмите кнопку ниже.", reply_markup=kb.main)