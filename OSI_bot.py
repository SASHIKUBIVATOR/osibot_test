from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Токен от BotFather
BOT_TOKEN = "7578798603:AAGEpMb_iPjGe_ixMC-TrBhT75VBSDZKxAw"

# Ваш личный ID, чтобы вы могли добавлять других пользователей
# ЗАМЕНИТЕ ЭТО ЧИСЛО НА ВАШ REALНЫЙ ID (узнайте через команду /myid)
YOUR_ADMIN_ID = 7266548192

# Файл для хранения ID разрешенных пользователей
ALLOWED_USERS_FILE = "allowed_users.txt"

# Загружаем список разрешенных пользователей из файла при запуске бота
def load_allowed_users():
    try:
        with open(ALLOWED_USERS_FILE, 'r') as file:
            return {int(line.strip()) for line in file if line.strip().isdigit()}
    except FileNotFoundError:
        open(ALLOWED_USERS_FILE, 'w').close()
        return set()

ALLOWED_USERS_SET = load_allowed_users()

# Функция проверки доступа
def is_user_allowed(user_id: int) -> bool:
    return user_id in ALLOWED_USERS_SET

# КОМАНДА ДЛЯ ПОЛУЧЕНИЯ СВОЕГО ID
async def myid_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    await update.message.reply_text(f"🆔 Ваш ID: `{user_id}`", parse_mode='Markdown')

# КОМАНДА ДЛЯ ДОБАВЛЕНИЯ ПОЛЬЗОВАТЕЛЯ (только для админа)
async def add_user_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    # Проверяем, что команду вызвал админ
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

# Обработчик команды /start (ТОЛЬКО ДЛЯ РАЗРЕШЕННЫХ)
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_user_allowed(user_id):
        await update.message.reply_text("У вас нет прав. Обратитесь к администратору")
        return
    await update.message.reply_text("Привет! Я твой первый бот! 👋")

# Обработчик команды /help (ТОЛЬКО ДЛЯ РАЗРЕШЕННЫХ)
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_user_allowed(user_id):
        await update.message.reply_text("⛔ Доступ запрещен.")
        return
    await update.message.reply_text("Я покажу это сообщение, если напишешь /help!")

# Обработчик текстовых сообщений (ТОЛЬКО ДЛЯ РАЗРЕШЕННЫХ)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_user_allowed(user_id):
        await update.message.reply_text("⛔ Доступ запрещен.")
        return
        
    text = update.message.text.lower()
    
    if 'привет' in text:
        await update.message.reply_text("И тебе привет! 😊")
    elif 'как дела' in text:
        await update.message.reply_text("Отлично! А у тебя?")
    else:
        await update.message.reply_text("Я еще учусь...")

# Обработчик ошибок
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f"Ошибка: {context.error}")

# Основная функция
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Добавляем обработчики команд
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("myid", myid_command))  # Новая команда
    app.add_handler(CommandHandler("adduser", add_user_command))  # Новая команда
    
    # Добавляем обработчик текстовых сообщений
    app.add_handler(MessageHandler(filters.TEXT, handle_message))
    
    # Обработчик ошибок
    app.add_error_handler(error_handler)
    
    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()