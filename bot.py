import logging
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ಲಾಗಿಂಗ್ ಸೆಟಪ್
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# ಅಧಿಕೃತ ವಿವರಗಳು
bot = telebot.TeleBot(TOKEN)
CHANNEL_USERNAME = "@Jnana_Abhivrudhi_Adda"

bot = telebot.TeleBot(BOT_TOKEN)

# ಕ್ವಿಜ್ ಪ್ರಶ್ನೆಗಳ ಡೇಟಾಬೇಸ್
QUIZ_DATABASE = {
    "current_affairs": [{"question": "ಪ್ರಚಲಿತ ವಿದ್ಯಮಾನಗಳ ಪ್ರಶ್ನೆ 1", "options": ["ಆಯ್ಕೆ A", "ಆಯ್ಕೆ B", "ಆಯ್ಕೆ C", "ಆಯ್ಕೆ D"], "correct": 0}],
    "history": [{"question": "ಇತಿಹಾಸದ ಪ್ರಶ್ನೆ 1", "options": ["ಆಯ್ಕೆ A", "ಆಯ್ಕೆ B", "ಆಯ್ಕೆ C", "ಆಯ್ಕೆ D"], "correct": 1}],
    "constitution": [{"question": "ಸಂವಿಧಾನದ ಪ್ರಶ್ನೆ 1", "options": ["ಆಯ್ಕೆ A", "ಆಯ್ಕೆ B", "ಆಯ್ಕೆ C", "ಆಯ್ಕೆ D"], "correct": 2}],
    "geography": [{"question": "ಭೂಗೋಳದ ಪ್ರಶ್ನೆ 1", "options": ["ಆಯ್ಕೆ A", "ಆಯ್ಕೆ B", "ಆಯ್ಕೆ C", "ಆಯ್ಕೆ D"], "correct": 0}],
    "science": [{"question": "ವಿಜ್ಞಾನದ ಪ್ರಶ್ನೆ 1", "options": ["ಆಯ್ಕೆ A", "ಆಯ್ಕೆ B", "ಆಯ್ಕೆ C", "ಆಯ್ಕೆ D"], "correct": 1}],
    "economics": [{"question": "ಅರ್ಥಶಾಸ್ತ್ರದ ಪ್ರಶ್ನೆ 1", "options": ["ಆಯ್ಕೆ A", "ಆಯ್ಕೆ B", "ಆಯ್ಕೆ C", "ಆಯ್ಕೆ D"], "correct": 2}],
    "maths": [{"question": "14 + 18 - 6 × 15 ÷ 24 = ?", "options": ["35", "42", "28", "30"], "correct": 0}],
    "reasoning": [{"question": "JLF, KOI, LRL, MUO, ?", "options": ["OYR", "NXR", "NRY", "MXT"], "correct": 1}],
    "english": [{"question": "Synonym of 'Beautiful'?", "options": ["Ugly", "Pretty", "Rough", "Sad"], "correct": 1}],
    "kannada": [{"question": "ಕನ್ನಡದ ಮೊದಲ ಉಪಲಬ್ಧ ಗ್ರಂಥ ಯಾವುದು?", "options": ["ಕವಿರಾಜಮಾರ್ಗ", "ವಡ್ಡಾರಾಧನೆ", "ಪಂಪಭಾರತ", "ಗದಾಯುದ್ಧ"], "correct": 0}],
    "computer": [{"question": "ಕಂಪ್ಯೂಟರ್‌ನ ಮೆದುಳು ಯಾವುದು?", "options": ["RAM", "CPU", "Hard Disk", "Monitor"], "correct": 1}],
    "pyp": [{"question": "ಹಿಂದಿನ ಪ್ರಶ್ನೆ ಪತ್ರಿಕೆಯ ಸ್ಯಾಂಪಲ್ ಪ್ರಶ್ನೆ?", "options": ["ಆಯ್ಕೆ A", "ಆಯ್ಕೆ B", "ಆಯ್ಕೆ C", "ಆಯ್ಕೆ D"], "correct": 0}]
}

user_quiz_state = {}

@bot.message_handler(commands=['start'])
def start_command(message):
    text = (
        f"I'm your friendly chatbot, here to talk and answer any question you have.\n\n"
        f"Please Join this Channel To Support Us: {CHANNEL_USERNAME}\n\n"
        f"Then use /startquiz Command To start the Quizzes"
    )
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=['startquiz'])
def startquiz_command(message):
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("📊 Current affairs", callback_data="main_current_affairs"),
        InlineKeyboardButton("📜 ಇತಿಹಾಸ", callback_data="main_history"),
        InlineKeyboardButton("⚖️ ಸಂವಿಧಾನ", callback_data="main_constitution"),
        InlineKeyboardButton("🌍 ಭೂಗೋಳ", callback_data="main_geography"),
        InlineKeyboardButton("🔬 ವಿಜ್ಞಾನ", callback_data="main_science"),
        InlineKeyboardButton("💰 ಅರ್ಥಶಾಸ್ತ್ರ", callback_data="main_economics")
    )
    markup.add(InlineKeyboardButton("📝 ಹಿಂದಿನ ಪ್ರಶ್ನೆ ಪತ್ರಿಕೆ", callback_data="main_pyp_menu"))
    markup.add(
        InlineKeyboardButton("🧮 Maths", callback_data="main_maths"),
        InlineKeyboardButton("🧠 Reasoning", callback_data="main_reasoning"),
        InlineKeyboardButton("🔤 English Grammar", callback_data="main_english"),
        InlineKeyboardButton("🗣️ ಕನ್ನಡ ಗ್ರಾಮರ್", callback_data="main_kannada")
    )
    markup.add(InlineKeyboardButton("💻 ಕಂಪ್ಯೂಟರ್", callback_data="main_computer"))
    
    bot.send_message(message.chat.id, "Select the Quiz type:", reply_markup=markup)

@bot.message_handler(commands=['add'])
def add_question_command(message):
    text = message.text.replace("/add", "").strip()
    if not text:
        bot.reply_to(message, "❌ ಫಾರ್ಮ್ಯಾಟ್ ತಪ್ಪು! ಈ ರೀತಿ ಬಳಸಿ:\n/add topic_name | ಪ್ರಶ್ನೆ | ಆಯ್ಕೆ1,ಆಯ್ಕೆ2,ಆಯ್ಕೆ3 | 0")
        return
    try:
        parts = [p.strip() for p in text.split("|")]
        topic = parts[0]
        question = parts[1]
        options = [o.strip() for o in parts[2].split(",")]
        correct = int(parts[3])
        
        if topic in QUIZ_DATABASE:
            QUIZ_DATABASE[topic].append({
                "question": question,
                "options": options,
                "correct": correct
            })
            bot.reply_to(message, f"✅ '{topic}' ವಿಭಾಗಕ್ಕೆ ಹೊಸ ಪ್ರಶ್ನೆ ಸೇರಿದೆ!\nಒಟ್ಟು ಪ್ರಶ್ನೆಗಳು: {len(QUIZ_DATABASE[topic])}")
        else:
            bot.reply_to(message, "❌ ತಪ್ಪು ಟಾಪಿಕ್ ಹೆಸರು!")
    except Exception:
        bot.reply_to(message, "❌ ಫಾರ್ಮ್ಯಾಟ್ ದೋಷ ಸಂಭವಿಸಿದೆ!")

@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    user_id = call.from_user.id
    user_name = call.from_user.first_name
    chat_id = call.message.chat.id

    if call.data == "main_pyp_menu":
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("MTS Previous Year Paper", callback_data="sub_mts"))
        markup.add(InlineKeyboardButton("CDS Previous Year Paper", callback_data="sub_cds"))
        markup.add(InlineKeyboardButton("UPSC Previous Year Paper", callback_data="sub_upsc"))
        bot.edit_message_text(f"@{user_name} selected Previous Year Papers\n\nSelect the Further Quiz :", chat_id, call.message.message_id, reply_markup=markup)

    elif call.data == "sub_mts":
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("Previous Paper 1", callback_data="set_mts_1"))
        markup.add(InlineKeyboardButton("Previous Paper 2", callback_data="set_mts_2"))
        bot.edit_message_text(f"@{user_name} selected MTS Previous year Paper\n\nSelect the Further Quiz type:", chat_id, call.message.message_id, reply_markup=markup)

    elif call.data.startswith("set_"):
        user_quiz_state[user_id] = {"section": "pyp"}
        markup = InlineKeyboardMarkup(row_width=3)
        markup.add(
            InlineKeyboardButton("20 Sec", callback_data="time_20"),
            InlineKeyboardButton("25 Sec", callback_data="time_25"),
            InlineKeyboardButton("30 Sec", callback_data="time_30")
        )
        markup.add(InlineKeyboardButton("45 Sec", callback_data="time_45"), InlineKeyboardButton("60 Sec", callback_data="time_60"))
        bot.edit_message_text(f"@{user_name} Chooses the MTS Previous Year Paper 2024 Set 1 quiz!\n\nSelect the time limit for each poll:", chat_id, call.message.message_id, reply_markup=markup)

    elif call.data.startswith("main_") and call.data != "main_pyp_menu":
        section = call.data.replace("main_", "")
        user_quiz_state[user_id] = {"section": section}
        markup = InlineKeyboardMarkup(row_width=3)
        markup.add(
            InlineKeyboardButton("20 Sec", callback_data="time_20"),
            InlineKeyboardButton("25 Sec", callback_data="time_25"),
            InlineKeyboardButton("30 Sec", callback_data="time_30")
        )
        markup.add(InlineKeyboardButton("45 Sec", callback_data="time_45"), InlineKeyboardButton("60 Sec", callback_data="time_60"))
        bot.edit_message_text(f"@{user_name} selected the topic.\n\nSelect the time limit for each poll:", chat_id, call.message.message_id, reply_markup=markup)

    elif call.data.startswith("time_"):
        seconds = int(call.data.split("_")[1])
        if user_id not in user_quiz_state:
            user_quiz_state[user_id] = {"section": "current_affairs"}
        user_quiz_state[user_id]["timer"] = seconds
        
        markup = InlineKeyboardMarkup()
        markup.row(
            InlineKeyboardButton("- 1/3", callback_data="neg_3"),
            InlineKeyboardButton("- 1/4", callback_data="neg_4"),
            InlineKeyboardButton("❌ No Negative", callback_data="neg_0")
        )
        bot.edit_message_text(f"🚀 @{user_name} has started the quiz!\nTime per question: {seconds} seconds\nGet ready — the quiz begins now! 🎯\n\n⚠️ Select Negative Marking (10 sec):", chat_id, call.message.message_id, reply_markup=markup)

    elif call.data.startswith("neg_"):
        neg_type = call.data.split("_")[1]
        user_quiz_state[user_id]["negative"] = neg_type
        user_quiz_state[user_id]["score"] = 0.0
        user_quiz_state[user_id]["current_q"] = 0
        send_next_question(chat_id, user_id)

def send_next_question(chat_id, user_id):
    state = user_quiz_state.get(user_id)
    if not state:
        return

    section = state.get("section", "current_affairs")
    q_index = state["current_q"]
    questions = QUIZ_DATABASE.get(section, QUIZ_DATABASE["current_affairs"])

    if q_index >= len(questions):
        show_results(chat_id, user_id)
        return

    q_data = questions[q_index]
    
    # ಟೆಲಿಗ್ರಾಂ ಅಧಿಕೃತ ಕ್ವಿಜ್ ಪೋಲ್ ಕಳುಹಿಸುವುದು
    bot.send_poll(
        chat_id=chat_id,
        question=f"{q_index + 1}/{len(questions)}: {q_data['question']}",
        options=q_data["options"],
        type="quiz",
        correct_option_id=q_data["correct"],
        open_period=state["timer"],
        is_anonymous=False
    )

@bot.poll_answer_handler(func=lambda answer: True)
def handle_poll_answer(answer):
    # ಟೆಲಿಗ್ರಾಂ ಪೋಲ್ ಹ್ಯಾಂಡ್ಲರ್ ವ್ಯವಸ್ಥೆ
    pass

def show_results(chat_id, user_id):
    state = user_quiz_state.get(user_id)
    try:
        chat_user = bot.get_chat(user_id)
        first_name = chat_user.first_name
    except Exception:
        first_name = "User"
        
    result_text = (
        f"🏆 *Quiz Results* 🏆\n\n"
        f"1) {first_name} - {state['score']:.2f} points\n\n"
        f"Join: {CHANNEL_USERNAME}\n"
        f"Start Quiz again with /startquiz"
    )
    bot.send_message(chat_id, result_text, parse_mode="Markdown")
    if user_id in user_quiz_state:
        del user_quiz_state[user_id]

# ನಿಮ್ಮ ಇಷ್ಟದಂತೆ ತೀರಾ ಕೊನೆಯಲ್ಲಿ ಬರುವ ರನ್ ಲೈನ್‌ಗಳು ಇವೇ!
if __name__ == "__main__":
    print("Bot Started...")
    bot.infinity_polling(skip_pending=True)