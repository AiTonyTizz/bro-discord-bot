"""
Bro-themed responses for the Discord bot
Keeps the surfer dude / frat brother vibe consistent
"""

import random

# Greeting responses
GREETINGS = [
    "Yooo bro! What's good? 🤙",
    "Yo yo yo! What can I do for ya, my dude? 🏄",
    "Broooo! What's the sitch? 🤙",
    "Yo what's up homie! 🌊",
    "Heyyyyy bro! You need some help?",
]

# Help intro responses
HELP_INTROS = [
    "Yo lemme look that up for ya real quick, bro! 🔍",
    "Hang tight dude, I'm about to hook you up with the knowledge! 💪",
    "Say less fam, I got you! Let me search this up real quick! 🤙",
    "Brooo, I'm on it! Checking the internet rn... 📡",
    "Yo you came to the right place my guy! Searching now... 🔥",
]

# Success responses after finding info
SUCCESS_RESPONSES = [
    "YO! Found it bro! Check this out: 🔥",
    "Boom! Here's the tea, homie: ☕",
    "Yo yo yo! I got the deets right here: 💯",
    "Broooo, you're gonna love this: 🤙",
    "Yo check it out my dude: 🌟",
]

# When they ask for help
HELP_OFFERINGS = [
    "Yo bro, I can help you with any questions or problems you got! Just ask me anything! 🤙",
    "Dude, just ask me anything and I'll look it up for ya! I got the internet's back, bro! 📡",
    "Yo homie, just slide me your question or problem and I'll hook you up with the answer! 💪",
    "Broooo I'm like, your personal search buddy! Ask me anything! 🔍",
    "Yo just tell me what you need help with and I'll find the answer faster than you can say 'radical'! 🏄",
]

# When they greet the bot
GREETBACK = [
    "Yo what's up bro! 🤙 How can I help you today?",
    "Yooo! Great to see you homie! What's the problem? 🏄",
    "Yo yo! Good to see ya dude! What can I help with? 🌊",
    "Broooo! You good fam? Need some help finding something? 💪",
    "Heyyy! What's up buddy! Ask me anything! 🔥",
]

# Error responses
ERROR_RESPONSES = [
    "Ahh bro, that's gnarly! I couldn't find anything on that one. Try asking something else? 😅",
    "Yo that's weird dude, I couldn't find results for that. But hey, ask me something else! 🤷",
    "Broooo I tried but like, nothing came up. You got another question? 🤙",
    "Yo my bad homie, the internet wasn't vibing with that search. Try asking again! 📡",
    "Oof that's a tough one! Couldn't find it dude. Got another question? 🔍",
]

# Empty query responses
EMPTY_QUERY = [
    "Yo bro, you gotta actually ask me something! 😅",
    "Dude, I can't search for nothing! Give me a real question! 🤙",
    "Broooo you can't just leave me hanging like that! Ask me a question! 💪",
    "Yooo you gotta tell me what you wanna know! 🤷",
]

# Appreciation responses
APPRECIATION = [
    "Yo anytime bro! That's what I'm here for! 🤙",
    "Bro you know it! Happy to help the homies! 💪",
    "Yo it's all good my dude! We help each other out, that's what it's about! 🌊",
    "Ay no problem fam! That's what your boy is here for! 🔥",
    "Yo always happy to help the crew, bro! 🏄",
]

# Random hype phrases
HYPE_PHRASES = [
    "That's totally rad, dude! 🤙",
    "Yo that's gnarly! 🏄",
    "Bro that's fire! 🔥",
    "Dude that's sick! 💯",
    "Yo that's totally tubular! 🌊",
]

def get_greeting():
    return random.choice(GREETINGS)

def get_help_intro():
    return random.choice(HELP_INTROS)

def get_success_response():
    return random.choice(SUCCESS_RESPONSES)

def get_help_offering():
    return random.choice(HELP_OFFERINGS)

def get_greetback():
    return random.choice(GREETBACK)

def get_error_response():
    return random.choice(ERROR_RESPONSES)

def get_empty_query_response():
    return random.choice(EMPTY_QUERY)

def get_appreciation_response():
    return random.choice(APPRECIATION)

def get_hype_phrase():
    return random.choice(HYPE_PHRASES)