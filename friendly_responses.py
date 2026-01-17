import random

RESPONSES = {
    "get_time": [
        "Samay ki kadar zaroori hai... abhi {time} baj rahe hain.",
        "Clock ke mutabiq abhi {time} hai.",
        "Aapka samay abhi {time} ho raha hai."
    ],
    "get_weather": [
        "Aaj ka mausam {desc} hai... temperature hai {temp}°C.",
        "Lagta hai Raxaul mein {desc} chal raha hai, temp {temp} degree.",
        "Weather report keh rahi hai {desc}, temp: {temp}°C"
    ],
    "greeting": [
        "Namaste {user}, kya haal chaal?",
        "Good to see you again, {user}!",
        "Aapka swagat hai, {user}!"
    ],
    "fallback": [
        "Mujhe samajh nahi aaya, kya aap repeat karenge?",
        "Thoda confuse ho gaya main... fir se bolenge?",
        "Yeh mujhe samajh nahi aaya... lekin main seekh raha hoon!"
    ]
}

def get_response(intent, **kwargs):
    import random
    if intent in RESPONSES:
        line = random.choice(RESPONSES[intent])
        return line.format(**kwargs)
    return random.choice(RESPONSES["fallback"])
