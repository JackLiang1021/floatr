import random
import pandas as pd
import matplotlib.pyplot as plt

def simulate_mines(
    starting_bankroll=100.0,
    bet_size=1.0,
    rounds=100,
    tiles=25,
    mines=1,
    picks=2,
    offered_multiplier=None,
    seed=random.random()
):
    rng = random.Random(seed)

    # Calculate survival probability for N picks
    p_safe = 1.0
    remaining_tiles = tiles
    remaining_mines = mines
    for _ in range(picks):
        p_safe *= (remaining_tiles - remaining_mines) / remaining_tiles
        remaining_tiles -= 1

    fair_multiplier = 1.0 / p_safe
    if offered_multiplier is None:
        offered_multiplier = fair_multiplier

    ev_per_dollar = p_safe * offered_multiplier - 1.0

    bankroll = starting_bankroll
    rows = []

    for r in range(1, rounds + 1):
        if bankroll < bet_size:
            rows.append({
                "Round": r,
                "Action": "No bet (insufficient funds)",
                "Win": False,
                "Net_Change": 0.0,
                "Bankroll": bankroll
            })
            continue

        # Simulate pick-by-pick
        win = True
        remaining_tiles = tiles
        remaining_mines = mines
        for _ in range(picks):
            if rng.randint(1, remaining_tiles) <= remaining_mines:
                win = False
                break
            remaining_tiles -= 1

        if win:
            net = bet_size * (offered_multiplier - 1.0)
        else:
            net = -bet_size

        bankroll += net
        rows.append({
            "Round": r,
            "Action": "Bet",
            "Win": win,
            "Net_Change": net,
            "Bankroll": bankroll
        })

    df = pd.DataFrame(rows)

    # Plot bankroll
    plt.plot(df["Round"], df["Bankroll"])
    plt.xlabel("Round")
    plt.ylabel("Bankroll ($)")
    plt.title(f"Bankroll over time — {mines} mine(s), {picks} pick(s), ${bet_size} bets")
    plt.tight_layout()
    plt.show()

    return df

# Example: Easy mode (1 mine), 2 picks, offered multiplier assumed ~1.061x
simulate_mines(
    starting_bankroll=100.0,
    bet_size=1.0,
    rounds=1000,
    mines=1,
    picks=1,
    offered_multiplier=	1.03
)
