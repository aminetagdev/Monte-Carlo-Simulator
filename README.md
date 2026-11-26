# Monte Carlo Probability Simulator

A Python script I built to test probability problems using Monte Carlo simulations. It runs trials from 100 up to 500,000 iterations to see how the experimental results get closer to the theoretical maths values, then saves the output to CSV files.

## What's in here
- **Estimating Pi:** Generates random points inside a $1 \times 1$ square and checks how many land inside the quarter-circle ($x^2 + y^2 \le 1$) to approximate $\pi$.
- **Monty Hall Problem:** Simulates the 3-door game show problem to compare win rates when sticking with your first choice vs. switching doors.

## How to run it
Open as a .py file, then run:

    python monte_carlo.py

Pick `1` or `2` in the terminal. It will print a results table and save either `pi_convergence.csv` or `monty_hall_results.csv`.
