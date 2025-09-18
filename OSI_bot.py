from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Токен от BotFather
BOT_TOKEN = "7578798603:AAGEpMb_iPjGe_ixMC-TrBhT75VBSDZKxAw"

YOUR_ADMIN_ID = 7266548192
ALLOWED_USERS_FILE = "allowed_users.txt"


def load_allowed_users():
    try:
        with open(ALLOWED_USERS_FILE, 'r') as file:
            return {int(line.strip()) for line in file if line.strip().isdigit()}
    except FileNotFoundError:
        open(ALLOWED_USERS_FILE, 'w').close()
        return set()


ALLOWED_USERS_SET = load_allowed_users()


def is_user_allowed(user_id: int) -> bool:
    return user_id in ALLOWED_USERS_SET


# Главное меню
def main_menu():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Основная информация")],
        [KeyboardButton("Модули ЧАВО")]],
        resize_keyboard=True
    )


# Подменю кнопки Главное меню -> Основная информация
def submenu_main_info():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Бизнес"),KeyboardButton("Пробив")],
         [KeyboardButton("Сеть"),KeyboardButton("Социальные сети")],
         [KeyboardButton("Спам"),KeyboardButton("Справочный ресурс")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )

# Подменю кнопки Главное меню -> Основная информация -> Бизнес
def submenu_buisness():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Почта"),KeyboardButton("Санкционный список")],
         [KeyboardButton("Физические лица"),KeyboardButton("Юридические лица")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Почта
def submenu_buisness_mail():
    return ReplyKeyboardMarkup(
         [[KeyboardButton("Физические лица(почта)"),KeyboardButton("Юридические лица(почта)")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Бизнес -> Санкционный список
def submenu_buisness_sanktion_list():
    return ReplyKeyboardMarkup(
        [
        [KeyboardButton("UK"),KeyboardButton("USA"),KeyboardButton("UA")],
         [KeyboardButton("EU"),KeyboardButton("БД миротворец")],
         [KeyboardButton("Назад")],
        ],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Бизнес -> Физические лица
def submenu_buisness_fithical_faces():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Физические лица(почта)"),KeyboardButton("Web Archive")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Бизнес -> Юридические лица
def submenu_buisness_yur_faces():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Юридические лица(почта)")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )

# Подменю кнопки Главное меню -> Основная информация -> Пробив
def submenu_probiv():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Боты Telegram")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )

# Подменю кнопки Главное меню -> Основная информация -> Сеть
def submenu_network():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Тематические форумы"),KeyboardButton("WhoIs")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Сеть -> Тематичесие форумы
def submenu_network_forums():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Формумы .onion")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Сеть -> WhoIS
def submenu_network_whois():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Whois"),KeyboardButton("IP")],
         [KeyboardButton("Web Archive"),KeyboardButton("Domen")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )

# Подменю кнопки Главное меню -> Основная информация -> Социальные сети
def submenu_social_network():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Вконтакте"),KeyboardButton("Ловушка"),KeyboardButton("Facebook")],
         [KeyboardButton("Instagram"),KeyboardButton("Linkedin"),KeyboardButton("Max")],
         [KeyboardButton("Одноклассники"),KeyboardButton("Telegram")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Социальные сети -> Вконтакте
def submenu_social_network_vk():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Архив Вконтакте"),KeyboardButton("Социальные связи"),KeyboardButton("Номер телефона")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Социальные сети -> Ловушка
def submenu_social_network_trap():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("NuIP")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Социальные сети -> Facebook
def submenu_social_network_facebook():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Социальные сети -> Instagram
def submenu_social_network_inst():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Социальные сети -> linkedin
def submenu_social_network_linkedin():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Социальные сети -> Max
def submenu_social_network_max():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Социальные сети -> Одноклассниики
def submenu_social_network_ok():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Социальные сети -> Telegram
def submenu_social_network_telegram():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Сообщения"),KeyboardButton("ID"),KeyboardButton("Сеть")],
         [KeyboardButton("Чаты"),KeyboardButton("Имя пользователя"),KeyboardButton("Номер телефона")],
        [KeyboardButton("Назад")]],
        resize_keyboard=True
    )

# Подменю кнопки Главное меню -> Основная информация -> Спам
def submenu_spam():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Назад")]],
        resize_keyboard=True
    )
# Подменю кнопки Главное меню -> Основная информация -> Справочный ресурс
def submenu_repository():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Назад")]],
        resize_keyboard=True
    )

# Подменю кнопки Модули ЧАВО(сделаем позже)
def submenu_modules_chavo():
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Социальные сети"),KeyboardButton("Бизнес"),KeyboardButton("Финансы")],
         [KeyboardButton("Сеть"),KeyboardButton("Справочные ресурсы"),KeyboardButton("Пробив")],
         [KeyboardButton("Назад")]],
        resize_keyboard=True
    )


# Команды
async def myid_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    await update.message.reply_text(f"🆔 Ваш ID: `{user_id}`", parse_mode='Markdown')


async def add_user_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id != YOUR_ADMIN_ID:
        await update.message.reply_text("⛔ Недостаточно прав.")
        return

    if not context.args:
        await update.message.reply_text("Использование: /adduser <user_id>")
        return

    try:
        new_user_id = int(context.args[0])
        if new_user_id in ALLOWED_USERS_SET:
            await update.message.reply_text("✅ Этот пользователь уже добавлен.")
        else:
            ALLOWED_USERS_SET.add(new_user_id)
            with open(ALLOWED_USERS_FILE, 'a') as file:
                file.write(f"{new_user_id}\n")
            await update.message.reply_text(f"✅ Пользователь {new_user_id} добавлен!")
    except ValueError:
        await update.message.reply_text("❌ ID должен быть числом.")


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_user_allowed(user_id):
        await update.message.reply_text("У вас нет прав. Обратитесь к администратору")
        return
    await update.message.reply_text("Привет! Я твой бот! 👋", reply_markup=main_menu())


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_user_allowed(user_id):
        await update.message.reply_text("⛔ Доступ запрещен.")
        return
    await update.message.reply_text("Я покажу это сообщение, если напишешь /help!")


# Обработка кнопок
# Обработка кнопок
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_user_allowed(user_id):
        await update.message.reply_text("⛔ Доступ запрещен.")
        return

    text = update.message.text

    # Главное меню
    if text == "Основная информация":
        await update.message.reply_text("Выберите раздел:", reply_markup=submenu_main_info())
        context.user_data["menu"] = "main_info"

    elif text == "Модули ЧАВО":
        await update.message.reply_text("Выберите модуль:", reply_markup=submenu_modules_chavo())
        context.user_data["menu"] = "modules_chavo"

    # Основная информация
    elif text == "Бизнес":
        await update.message.reply_text("Раздел Бизнес:", reply_markup=submenu_buisness())
        context.user_data["menu"] = "buisness"

    elif text == "Почта":
        await update.message.reply_text("Почтовые сервисы:", reply_markup=submenu_buisness_mail())
        context.user_data["menu"] = "buisness_mail"

    elif text == "Санкционный список":
        await update.message.reply_text("Выберите страну:", reply_markup=submenu_buisness_sanktion_list())
        context.user_data["menu"] = "buisness_sanktion"

    elif text == "Физические лица":
        await update.message.reply_text("Физические лица:", reply_markup=submenu_buisness_fithical_faces())
        context.user_data["menu"] = "buisness_fiz"

    elif text == "Юридические лица":
        await update.message.reply_text("Юридические лица:", reply_markup=submenu_buisness_yur_faces())
        context.user_data["menu"] = "buisness_yur"

    elif text == "Пробив":
        await update.message.reply_text("Методы пробива:", reply_markup=submenu_probiv())
        context.user_data["menu"] = "probiv"

    elif text == "Сеть":
        await update.message.reply_text("Раздел Сеть:", reply_markup=submenu_network())
        context.user_data["menu"] = "network"

    elif text == "Тематические форумы":
        await update.message.reply_text("Форумы:", reply_markup=submenu_network_forums())
        context.user_data["menu"] = "network_forums"

    elif text == "WhoIs":
        await update.message.reply_text("Инструменты WhoIs:", reply_markup=submenu_network_whois())
        context.user_data["menu"] = "network_whois"

    elif text == "Социальные сети":
        await update.message.reply_text("Выберите соцсеть:", reply_markup=submenu_social_network())
        context.user_data["menu"] = "social_network"

    elif text == "Вконтакте":
        await update.message.reply_text("Раздел ВК:", reply_markup=submenu_social_network_vk())
        context.user_data["menu"] = "vk"

    elif text == "Ловушка":
        await update.message.reply_text("Trap-сервисы:", reply_markup=submenu_social_network_trap())
        context.user_data["menu"] = "trap"

    elif text == "Facebook":
        await update.message.reply_text("Раздел Facebook:", reply_markup=submenu_social_network_facebook())
        context.user_data["menu"] = "facebook"

    elif text == "Instagram":
        await update.message.reply_text("Раздел Instagram:", reply_markup=submenu_social_network_inst())
        context.user_data["menu"] = "instagram"

    elif text == "Linkedin":
        await update.message.reply_text("Раздел Linkedin:", reply_markup=submenu_social_network_linkedin())
        context.user_data["menu"] = "linkedin"

    elif text == "Max":
        await update.message.reply_text("Раздел Max:", reply_markup=submenu_social_network_max())
        context.user_data["menu"] = "max"

    elif text == "Одноклассники":
        await update.message.reply_text("Раздел ОК:", reply_markup=submenu_social_network_ok())
        context.user_data["menu"] = "ok"

    elif text == "Telegram":
        await update.message.reply_text("Раздел Telegram:", reply_markup=submenu_social_network_telegram())
        context.user_data["menu"] = "telegram"

    elif text == "Спам":
        await update.message.reply_text("Раздел Спам:", reply_markup=submenu_spam())
        context.user_data["menu"] = "spam"

    elif text == "Справочный ресурс":
        await update.message.reply_text("Справочники:", reply_markup=submenu_repository())
        context.user_data["menu"] = "repository"

    # Кнопка "Назад"
    elif text == "Назад":
        current = context.user_data.get("menu", "main")
        if current in ["main_info", "modules_chavo"]:
            await update.message.reply_text("Возврат в главное меню", reply_markup=main_menu())
            context.user_data["menu"] = "main"

        elif current in ["buisness", "probiv", "network", "social_network", "spam", "repository"]:
            await update.message.reply_text("Назад в Основная информация", reply_markup=submenu_main_info())
            context.user_data["menu"] = "main_info"

        elif current in ["buisness_mail", "buisness_sanktion", "buisness_fiz", "buisness_yur"]:
            await update.message.reply_text("Назад в Бизнес", reply_markup=submenu_buisness())
            context.user_data["menu"] = "buisness"

        elif current in ["network_forums", "network_whois"]:
            await update.message.reply_text("Назад в Сеть", reply_markup=submenu_network())
            context.user_data["menu"] = "network"

        elif current in ["vk", "trap", "facebook", "instagram", "linkedin", "max", "ok", "telegram"]:
            await update.message.reply_text("Назад в Социальные сети", reply_markup=submenu_social_network())
            context.user_data["menu"] = "social_network"

        else:
            await update.message.reply_text("Возврат в главное меню", reply_markup=main_menu())
            context.user_data["menu"] = "main"

    else:
        await update.message.reply_text("Я еще учусь... 🙃")



async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f"Ошибка: {context.error}")


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("myid", myid_command))
    app.add_handler(CommandHandler("adduser", add_user_command))

    app.add_handler(MessageHandler(filters.TEXT, handle_message))
    app.add_error_handler(error_handler)

    print("Бот запущен...")
    app.run_polling()


if __name__ == "__main__":
    main()
