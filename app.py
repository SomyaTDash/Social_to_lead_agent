from utils import detect_intent, answer_query, mock_lead_capture

# Memory / State
state = {
    "lead_mode": False,
    "name": "",
    "email": "",
    "platform": ""
}

print("=== AutoStream AI Agent ===")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Agent: Goodbye!")
        break

    # Lead Collection Flow
    if state["lead_mode"]:

        if state["name"] == "":
            state["name"] = user
            print("Agent: Please share your email.")
            continue

        elif state["email"] == "":
            state["email"] = user
            print("Agent: Which creator platform do you use? (YouTube / Instagram / TikTok)")
            continue

        elif state["platform"] == "":
            state["platform"] = user

            mock_lead_capture(
                state["name"],
                state["email"],
                state["platform"]
            )

            print("Agent: Thank you! Our team will contact you soon.")
            break

    # Detect Intent
    intent = detect_intent(user)

    # Greeting
    if intent == "greeting":
        print("Agent: Hello! Welcome to AutoStream.")
        print("Agent: I can help with pricing, plans, and signups.")

    # Pricing / Product Query
    elif intent == "pricing":
        reply = answer_query(user)
        print("Agent:", reply)
    # High Intent Lead
    elif intent == "high_intent":
        state["lead_mode"] = True
        print("Agent: Great! I'd love to help you get started.")
        print("Agent: May I know your name?")

    # General Query
    else:
        reply = answer_query(user)
        print("Agent:", reply)