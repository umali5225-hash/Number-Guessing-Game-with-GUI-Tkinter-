# ============================================================
#   PROJECT 3: Number Guessing Game
#   Author   : SkillInfyTech Internship
#   Description: A fun CLI number guessing game with
#                difficulty levels, hints, and score tracking.
# ============================================================

import random
import time

# ── Difficulty Settings ───────────────────────────────────────

LEVELS = {
    "1": {"name": "Easy",   "range": (1, 50),  "attempts": 10},
    "2": {"name": "Medium", "range": (1, 100), "attempts": 7},
    "3": {"name": "Hard",   "range": (1, 200), "attempts": 5},
}

# ── Leaderboard (session-based) ───────────────────────────────

leaderboard = []


# ── Display Helpers ───────────────────────────────────────────

def print_banner():
    print("\n" + "=" * 55)
    print("         🎯 Number Guessing Game")
    print("=" * 55)


def print_leaderboard():
    if not leaderboard:
        print("\n  No scores yet.\n")
        return
    print("\n  🏆 LEADERBOARD (This Session)")
    print("  " + "-" * 40)
    print(f"  {'Rank':<6} {'Player':<15} {'Level':<10} {'Attempts'}")
    print("  " + "-" * 40)
    sorted_lb = sorted(leaderboard, key=lambda x: x["attempts"])
    for i, entry in enumerate(sorted_lb, 1):
        print(f"  {i:<6} {entry['player']:<15} {entry['level']:<10} {entry['attempts']}")
    print()


def get_hint(secret, guess, rng):
    """Give a warm/cold hint based on how close the guess is."""
    diff = abs(secret - guess)
    span = rng[1] - rng[0]
    if diff == 0:
        return "🎯 Exact!"
    elif diff <= span * 0.05:
        return "🔥 Burning hot!"
    elif diff <= span * 0.15:
        return "♨️  Very warm!"
    elif diff <= span * 0.30:
        return "🌡️  Warm"
    elif diff <= span * 0.50:
        return "❄️  Cold"
    else:
        return "🧊 Freezing cold!"


# ── Game Logic ─────────────────────────────────────────────────

def choose_difficulty():
    print("\n  Select Difficulty Level:")
    for key, val in LEVELS.items():
        r = val["range"]
        print(f"    {key}. {val['name']:<8} → Range: {r[0]}-{r[1]}, Max Attempts: {val['attempts']}")
    while True:
        choice = input("\n  Your choice (1/2/3): ").strip()
        if choice in LEVELS:
            return LEVELS[choice]
        print("  ⚠️  Invalid. Please enter 1, 2, or 3.")


def play_game(player_name):
    level  = choose_difficulty()
    rng    = level["range"]
    limit  = level["attempts"]
    secret = random.randint(*rng)

    print(f"\n  🎮 Game Start! Guess a number between {rng[0]} and {rng[1]}.")
    print(f"  You have {limit} attempts. Good luck, {player_name}!\n")

    attempts = 0
    start    = time.time()

    while attempts < limit:
        remaining = limit - attempts
        print(f"  Attempts remaining: {remaining}")

        try:
            guess = int(input(f"  Your guess ({rng[0]}-{rng[1]}): ").strip())
        except ValueError:
            print("  ⚠️  Please enter a valid number.\n")
            continue

        if guess < rng[0] or guess > rng[1]:
            print(f"  ⚠️  Out of range! Guess between {rng[0]} and {rng[1]}.\n")
            continue

        attempts += 1

        if guess == secret:
            elapsed = time.time() - start
            print(f"\n  🎉 Congratulations {player_name}! You guessed it!")
            print(f"  ✅ The number was: {secret}")
            print(f"  📊 Attempts used : {attempts}/{limit}")
            print(f"  ⏱️  Time taken    : {elapsed:.1f} seconds\n")

            leaderboard.append({
                "player"  : player_name,
                "level"   : level["name"],
                "attempts": attempts,
            })
            return True
        else:
            direction = "📈 Too High!" if guess > secret else "📉 Too Low!"
            hint      = get_hint(secret, guess, rng)
            print(f"  {direction}  {hint}\n")

    print(f"\n  💀 Game Over! You've used all {limit} attempts.")
    print(f"  🔍 The correct number was: {secret}\n")
    return False


def show_stats(wins, losses):
    total = wins + losses
    if total == 0:
        return
    print(f"\n  📈 Session Stats → Played: {total} | Won: {wins} | Lost: {losses} | Win Rate: {(wins/total)*100:.0f}%")


# ── Main ──────────────────────────────────────────────────────

def main():
    print_banner()
    print("\n  Welcome to the Number Guessing Game!")
    print("  Try to guess the secret number with as few attempts as possible.\n")

    player_name = input("  Enter your name: ").strip()
    if not player_name:
        player_name = "Player"

    wins   = 0
    losses = 0

    while True:
        result = play_game(player_name)
        if result:
            wins += 1
        else:
            losses += 1

        show_stats(wins, losses)

        print("\n  What would you like to do?")
        print("    1. Play Again")
        print("    2. View Leaderboard")
        print("    3. Quit")
        choice = input("\n  Your choice (1/2/3): ").strip()

        if choice == "1":
            print("\n" + "-" * 55)
            continue
        elif choice == "2":
            print_leaderboard()
            again = input("  Play another round? (yes/no): ").strip().lower()
            if again not in ["yes", "y"]:
                break
        else:
            break

    print(f"\n  Thanks for playing, {player_name}! 👋")
    show_stats(wins, losses)
    print_leaderboard()
    print()


if __name__ == "__main__":
    main()
