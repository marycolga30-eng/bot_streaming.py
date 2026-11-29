
import os
import random
import string
import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("TELEGRAM_TOKEN", "")

def generar_acceso(plataforma="Netflix"):
    prefijo = plataforma.lower()[:4]
    usuario = f"{prefijo}_{''.join(random.choices(string.ascii_lowercase + string.digits, k=4))}"
    password = f"{''.join(random.choices(string.ascii_uppercase, k=2))}-{random.randint(1000,9999)}-{''.join(random.choices(string.ascii_letters, k=2))}"
    vence = (datetime.date.today() + datetime.timedelta(days=30)).strftime("%d/%m/%Y")
    return usuario, password, vence

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 ¡Bienvenido a tu Bot de Accesos!\n\n"
        "/miacceso - Ver tu acceso actual\n"
        "/renovar - Renovar este mes\n"
        "/soporte - Contactar al admin"
    )

async def miacceso(update: Update, context: ContextTypes.DEFAULT_TYPE):
    usuario, password, vence = generar_acceso("Netflix")
    await update.message.reply_text(
        f"🎬 TU ACCESO ACTUAL\n\n"
        f"Usuario: `{usuario}`\n"
        f"Contraseña: `{password}`\n"
        f"Vence: {vence}\n\n"
        f"Copia y pega para entrar",
        parse_mode="Markdown"
    )

async def renovar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    usuario, password, vence = generar_acceso("Netflix")
    await update.message.reply_text(
        f"✅ RENOVADO\n\n"
        f"Nuevo Usuario: `{usuario}`\n"
        f"Nueva Contraseña: `{password}`\n"
        f"Vence: {vence}",
        parse_mode="Markdown"
    )

if __name__ == "__main__":
    if not TOKEN:
        print("ERROR: No hay TOKEN. Pon TELEGRAM_TOKEN en variables de entorno")
        exit(1)
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("miacceso", miacceso))
    app.add_handler(CommandHandler("renovar", renovar))
    print("Bot online...")
    app.run_polling()
