from sps_game import play_sps
from dice_game import play_dice
from utils import play_again, print_header
from score_manager import load_score, save_score, show_score
from history import show_history

def play_series(game_func, score, rounds=3):
    for i in range(rounds):
        print(f"\n--- Round {i+1} ---")
        game_func(score)

def main_menu():
    score = load_score()

    while True:
        print_header("🎮 GAME HUB")
        print("1. Stone-Paper-Scissors")
        print("2. Dice Roll Game")
        print("3. Show Score")
        print("4. Show History")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            play_series(play_sps, score)
            show_score(score)

        elif choice == "2":
            play_series(play_dice, score)
            show_score(score)

        elif choice == "3":
            show_score(score)

        elif choice == "4":
            show_history()

        elif choice == "5":
            save_score(score)
            print("👋 Thanks for playing!")
            break

        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main_menu()