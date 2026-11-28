# Bot Streaming - Accesos Mensuales

Bot de Telegram que genera ID, usuario y contraseña diferente por cliente cada mes.

## Archivos
- bot_streaming.py : código del bot
- requirements.txt : dependencias
- .gitignore : ignora archivos locales

## Como desplegar en Render
1. Sube esta carpeta completa a GitHub
2. En Render crea un Background Worker
3. Build Command: pip install -r requirements.txt
4. Start Command: python bot_streaming.py
5. Variable: TELEGRAM_TOKEN = tu token de BotFather
6. Deploy -> Live

## Comandos del bot
/start - bienvenida
/miacceso - ver acceso actual
/renovar - generar nuevo del mes
