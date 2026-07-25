from telegram import Update
from telegram.ext import ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send greeting message when user sends /start."""
    await update.message.reply_text(
        "Welcome to Admin Guard Bot! 🛡️\n\n"
        "I help you manage admin permissions in Telegram channels.\n\n"
        "Use /help for available commands."
    )
