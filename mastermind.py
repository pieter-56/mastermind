import random

def generate_number():
    # Genereer een lijst van 4 verschillende cijfers van 0-9
    digits = list(range(10))
    random.shuffle(digits)
    return digits[:4]

def get_guess():
    while True:
        guess = input("Voer 4 verschillende cijfers in: ")
        if len(guess) != 4 or not guess.isdigit():
            print("Je moet precies 4 cijfers invoeren!")
            continue
        guess_digits = [int(d) for d in guess]
        if len(set(guess_digits)) != 4:
            print("De cijfers moeten verschillend zijn!")
            continue
        return guess_digits

def give_feedback(secret, guess):
    correct_place = sum(s == g for s, g in zip(secret, guess))
    correct_number = sum(min(secret.count(d), guess.count(d)) for d in set(guess)) - correct_place
    return correct_place, correct_number

def play_game():
    secret = generate_number()
    attempts = 0
    print("Welkom bij het raadspel! Raad de 4-cijferige code.")

    while True:
        attempts += 1
        guess = get_guess()
        correct_place, correct_number = give_feedback(secret, guess)
        
        if correct_place == 4:
            print(f"Gefeliciteerd! Je hebt de code {''.join(map(str, secret))} geraden in {attempts} pogingen.")
            break
        else:
            print(f"{correct_place} cijfer(s) goed op de juiste plek, {correct_number} cijfer(s) goed maar op de verkeerde plek.")

play_game()
