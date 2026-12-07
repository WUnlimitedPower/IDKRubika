from idk_rubika import (
    Application, CommandHandler, Context, Update
)

app = Application("Meow")

async def start(update: Update, context: Context):
    if not update.new_message:
        return

    chat_id = update.chat_id
    user_id = "..."
    
    test = await context.bot.get_chat_member(
        chat_id,user_id
    )
    print(test)
    
app.add_handler(CommandHandler("idk", start))

app.run_polling()
