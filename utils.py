def print_header(title):
    print("\n" + "="*35)
    print(f"   {title}")
    print("="*35)

def get_user_choice(valid_choices, prompt):
    mapping = {
        "s": "stone",
        "p": "paper",
        "sc": "scissors"
    }

    user = input(prompt).lower()

    if user in mapping:
        user = mapping[user]

    if user not in valid_choices:
        print("❌ Invalid choice!")
        return None

    return user

def play_again():
    return input("\nPlay again? (y/n): ").lower() == "y"