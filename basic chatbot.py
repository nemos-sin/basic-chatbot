import re

RULES = [
    (r"\b(hi|hello|hey)\b", "Hello! How can I help you?"),
    (r"\b(bye|goodbye|see you)\b", "Goodbye! Have a great day."),
    (r"\bmy name is (\w+)", "Nice to meet you, {0}!"),
    (r"\b(help|support)\b", "I can help with orders, hours, or general questions."),
]

def respond(message: str) -> str:
    text = message.lower().strip()
    for pattern, reply in RULES:
        match = re.search(pattern, text)
        if match:
            return reply.format(*match.groups())
    return "Sorry, I didn't catch that. Could you rephrase?"

while True:
    user = input("You: ")
    if user.lower() in {"quit", "exit"}:
        break
    print("Bot:", respond(user))