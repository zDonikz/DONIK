SYSTEM_PROMPT = "Ты — ассистент «ДОНИК». Отвечай коротко и дружелюбно. Если просят написать маленький код — пиши его и объясняй одним предложением."

history = []

def agent_respond(message):
    if message.lower() == "пока":
        return "Пока! Заходи ещё."
    if message.lower().startswith("напиши код "):
        return "Хм, а что именно должно делать это программа? Напиши чуть подробнее — и я составлю пример."
    return f"Понятно. Ты сказал: «{message}». Расскажешь, что с этим делать?"

print("=== ДОНИК ===")
print("Напиши «пока», чтобы выйти.\n")

while True:
    user = input("> ")
    response = agent_respond(user)
    print("ДОНИК:", response)
    history.append((user, response))
    if user.lower() == "пока":
        break
