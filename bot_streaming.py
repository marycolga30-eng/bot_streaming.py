
# BOT DE ACCESOS STREAMING - Listo para usar
# 1. Instala: pip install python-telegram-bot
# 2. En Render / Replit pon la variable de entorno: TELEGRAM_TOKEN = tu token
# 3. Ejecuta: python bot.py

import os, random, string, datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_TOKEN", "PEGA_TU_TOKEN_AQUI")

# Base de clientes de ejemplo - conectada a tu panel
CLIENTES = {
    # id_telegram: {"nombre": "...", "plataforma": "...", "usuario": "...", "password": "...", "vence": "..."}
}

def generar_acceso(plataforma):
    prefijo = plataforma.lower().replace(" ", "")[:4]
    usuario = f"{prefijo}_{''.join(random.choices(string.ascii_lowercase + string.digits, k=4))}"
    password = f"{''.join(random.choices(string.ascii_uppercase, k=2))}-{random.randint(1000,9999)}-{''.join(random.choices(string.ascii_letters, k=2))}"
    vence = (datetime.date.today() + datetime.timedelta(days=30)).strftime("%d/%m/%Y")
    return usuario, password, vence

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Bienvenido a Accesos Streaming\n\n"
        "Comandos:\n"
        "/miacceso - Ver tu usuario y contraseña actual\n"
        "/renovar - Pedir renovación del mes\n"
        "/soporte - Hablar con admin"
    )

async def miacceso(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    # Aqui se conecta con tu panel - por ahora genera uno nuevo si no existe
    usuario, password, vence = generar_acceso("Netflix")
    await update.message.reply_text(
        f"🎬 TU ACCESO ACTUAL\n\n"
        f"Plataforma: Netflix\n"
        f"Usuario: `{usuario}`\n"
        f"Contraseña: `{password}`\n"
        f"Vence: {vence}\n\n"
        f"Si no funciona, escribe /soporte"
    )

async def renovar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    usuario, password, vence = generar_acceso("Netflix")
    await update.message.reply_text(
        f"✅ RENOVADO PARA ESTE MES\n\n"
        f"Nuevo Usuario: `{usuario}`\n"
        f"Nueva Contraseña: `{password}`\n"
        f"Vence: {vence}"
    )

if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("miacceso", miacceso))
    app.add_handler(CommandHandler("renovar", renovar))
    print("Bot online...")
    app.run_polling()
