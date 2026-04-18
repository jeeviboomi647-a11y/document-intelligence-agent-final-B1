NUMBERS = {
    "one": 1, "two": 2, "three": 3,
    "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "hundred": 100
}

def word_to_number(text):
    words = text.lower().split()
    total = 0

    for word in words:
        if word in NUMBERS:
            total += NUMBERS[word]

    return total if total > 0 else None