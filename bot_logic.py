import random

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)

    return password

def gen_emoji():
    emoji = ["😀", "😂", "😍", "🥳"]
    return random.choice(emoji)

def virar_moeda():
    virar = random.randint(0, 1)

    if virar == 0:
        return "cara"
    else:
        return "coroa"