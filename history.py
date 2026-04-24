history = []

def add_history(game, result):
    history.append((game, result))

def show_history():
    print("\n📜 Game History:")
    if not history:
        print("No games played yet.")
        return

    for game, result in history:
        print(f"{game} -> {result}")