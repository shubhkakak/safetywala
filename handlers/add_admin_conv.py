from telegram.ext import ConversationHandler

def build_add_admin_conv() -> ConversationHandler:
    return ConversationHandler(
        entry_points=[],
        states={},
        fallbacks=[],
    )
