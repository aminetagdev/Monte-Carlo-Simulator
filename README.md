# Monte Carlo Probability Simulator

A Python command-line script that runs Monte Carlo simulations across scaling sample sizes (from 100 up to 500,000 trials) to test convergence against theoretical probabilities and export the results to CSV.

## Simulations included
- **Pi Estimation:** Drops random points into a unit square $[0, 1]^2$ and calculates the proportion landing inside the unit quarter-circle ($x^2 + y^2 \le 1$) to approximate $\pi$ and track how percentage error shrinks as $N$ grows.
- **Monty Hall Problem:** Simulates the classic three-door probability problem to compare empirical win rates when staying vs. switching doors against the theoretical $66.67\%$ win rate.

## How to run it
Open as a .py file then run:

```bash
python monte_carlo.py
```

Select `1` or `2` when prompted. The script prints a convergence table to the terminal and writes the output data to `pi_convergence.csv` or `monty_hall_results.csv`.
