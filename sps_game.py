import random
from utils import get_user_choice, print_header
from score_manager import update_score
from history import add_history

def play_sps(score):
    print_header("STONE PAPER SCISSORS")

    choices = ["stone", "paper", "scissors"]
    user = get_user_choice(choices, "Enter Stone / Paper / Scissors: ")

    if not user:
        return

    computer = random.choice(choices)

    print(f"🧑 You chose: {user}")
    print(f"💻 Computer chose: {computer}")

    if user == computer:
        print("🤝 It's a Draw!")
        update_score(score, "draw")
        add_history("SPS", "Draw")

    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        print("🎉 You Win!")
        update_score(score, "user")
        add_history("SPS", "Win")

    else:
        print("😢 You Lose!")
        update_score(score, "computer")
        add_history("SPS", "Lose")