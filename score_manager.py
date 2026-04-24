import os

def load_score():
    if os.path.exists("score.txt"):
        with open("score.txt", "r") as f:
            return eval(f.read())
    return {"user": 0, "computer": 0, "draw": 0}

def save_score(score):
    with open("score.txt", "w") as f:
        f.write(str(score))

def update_score(score, result):
    score[result] += 1

def show_score(score):
    print(f"\n📊 Score -> You: {score['user']} | Computer: {score['computer']} | Draws: {score['draw']}")