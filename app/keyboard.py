from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup

main = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Оставить заявку', callback_data='apply')],
])

phone_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='📱 Отправить номер телефона', request_contact=True)],
    [KeyboardButton(text='❌ Отмена')],
], resize_keyboard=True, one_time_keyboard=False, input_field_placeholder="Выберите пункт меню.")


department = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Проблема с принтером или МФУ', callback_data='Проблема с принтером или МФУ')],
    [InlineKeyboardButton(text='Перенос рабочего места', callback_data='Перенос рабочего места')],
    [InlineKeyboardButton(text='Проблема с компьютером', callback_data='Проблема с компьютером')],
    [InlineKeyboardButton(text='Электронная подпись (ЭЦП)', callback_data='Электронная подпись (ЭЦП)')],
    [InlineKeyboardButton(text='Видеонаблюдение', callback_data='Видеонаблюдение')],
    [InlineKeyboardButton(text='Барс', callback_data='Барс')],
    [InlineKeyboardButton(text='Нет связи (Интернет)', callback_data='Нет связи (Интернет)')],
    [InlineKeyboardButton(text='Телефония', callback_data='Телефония')],
])

done_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="✅ Готово")],
    [KeyboardButton(text='❌ Отмена')]
], resize_keyboard=True, one_time_keyboard=False)

approve_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅ Да, всё верно', callback_data='approve'),
     InlineKeyboardButton(text='✏️ Изменить', callback_data='edit')],
])

cancel_kb = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='❌ Отмена')]
], resize_keyboard=True, one_time_keyboard=False)