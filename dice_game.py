import random
from utils import print_header
from score_manager import update_score
from history import add_history

def play_dice(score):
    print_header("DICE GAME")

    input("Press Enter to roll the dice...")

    user_roll = random.randint(1, 6)
    computer_roll = random.randint(1, 6)

    print(f"🎲 You rolled: {user_roll}")
    print(f"💻 Computer rolled: {computer_roll}")

    if user_roll > computer_roll:
        print("🎉 You Win!")
        update_score(score, "user")
        add_history("Dice", "Win")

    elif user_roll < computer_roll:
        print("😢 You Lose!")
        update_score(score, "computer")
        add_history("Dice", "Lose")

    else:
        print("🤝 It's a Draw!")
        update_score(score, "draw")
        add_history("Dice", "Draw")