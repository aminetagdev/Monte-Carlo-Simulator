import csv
import math
import random


def main():
    print("--- Monte Carlo Probability Simulator ---")
    print("1. Estimate Pi (Unit Circle)")
    print("2. Monty Hall Problem (Stay vs Switch)")

    while True:
        choice = input("Pick a simulation (1 or 2): ").strip()
        if choice in ["1", "2"]:
            break
        print("Please enter 1 or 2.")

    # test across increasing sample sizes to observe convergence
    sample_sizes = [100, 1000, 10000, 100000, 500000]

    if choice == "1":
        run_pi_simulation(sample_sizes)
    else:
        run_monty_hall(sample_sizes)


def estimate_pi(trials):
    inside_circle = 0

    for _ in range(trials):
        # pick a random point in the unit square [0, 1] x [0, 1]
        x = random.random()
        y = random.random()

        # check if the point lands inside the quarter-circle of radius 1
        if x * x + y * y <= 1.0:
            inside_circle += 1

    # area of quarter-circle is pi/4, so pi is approx 4 * (inside / total)
    return 4 * (inside_circle / trials)


def run_pi_simulation(sample_sizes):
    print("\nTrials     | Estimated Pi | True Pi    | % Error")
    print("-" * 52)

    rows = [["Trials", "Estimated Pi", "True Pi", "Percentage Error"]]

    for n in sample_sizes:
        pi_est = estimate_pi(n)
        error = abs(pi_est - math.pi) / math.pi * 100

        print(f"{n:<10} | {pi_est:<12.6f} | {math.pi:<10.6f} | {error:.4f}%")
        rows.append([n, round(pi_est, 6), round(math.pi, 6), round(error, 4)])

    save_csv("pi_convergence.csv", rows)
    print("\nSaved results to pi_convergence.csv")


def simulate_monty_hall(trials):
    stay_wins = 0
    switch_wins = 0

    for _ in range(trials):
        # 0, 1, 2 represent the three doors; randomly place the prize
        prize_door = random.randint(0, 2)
        player_pick = random.randint(0, 2)

        # if the player picked the prize initially, staying wins
        if player_pick == prize_door:
            stay_wins += 1
        else:
            # otherwise the host reveals the remaining empty door, so switching always wins
            switch_wins += 1

    stay_rate = (stay_wins / trials) * 100
    switch_rate = (switch_wins / trials) * 100
    return stay_rate, switch_rate


def run_monty_hall(sample_sizes):
    print("\nTrials     | Stay Win % | Switch Win % | Theoretical Switch %")
    print("-" * 62)

    rows = [["Trials", "Stay Win %", "Switch Win %", "Theoretical Switch %"]]
    theoretical = 200 / 3  # 66.67%

    for n in sample_sizes:
        stay_rate, switch_rate = simulate_monty_hall(n)

        print(f"{n:<10} | {stay_rate:<10.2f} | {switch_rate:<12.2f} | {theoretical:.2f}%")
        rows.append([n, round(stay_rate, 2), round(switch_rate, 2), round(theoretical, 2)])

    save_csv("monty_hall_results.csv", rows)
    print("\nSaved results to monty_hall_results.csv")


def save_csv(filename, rows):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


if __name__ == "__main__":
    main()