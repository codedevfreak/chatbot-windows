from src.chatbot import ChatBot
import nltk

# Download NLTK punkt sekali
nltk.download("punkt")

bot = ChatBot(intents_file="data/intents.json")

print("Chatbot aktif! Ketik 'exit' untuk keluar.")
while True:
    user_input = input("You: ")
    if user_input.strip().lower() == "exit":
        print("Bot: Sampai jumpa!")
        break
    print("Bot:", bot.get_response(user_input))
