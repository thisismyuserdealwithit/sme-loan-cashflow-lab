"""Compare equal net loan advances and month-end settlements. Python 3, standard library."""
from math import expm1, log1p


def payment_factor(rate, months):
    """Monthly payment per unit borrowed, with rate entered as annual percent."""
    monthly = rate / 1200
    return monthly / -expm1(-months * log1p(monthly)) if monthly else 1 / months


def quote(cash, rate, fee, months, payoff):
    """The payoff is immediately after the scheduled payment in the specified month."""
    if cash <= 0 or rate < 0 or not 0 <= fee < 100 or not 0 <= payoff <= months or months < 1:
        raise ValueError("Check the amount, annual rate, fee, term and payoff month.")
    gross = cash / (1 - fee / 100)
    instalment = gross * payment_factor(rate, months)
    remaining = months - payoff
    balance = instalment / payment_factor(rate, remaining) if remaining else 0
    cost = instalment * payoff + balance - cash
    return gross, instalment, balance, cost


def saving(cash, fee, months, payoff, rate_a=9, rate_b=6.5):
    return quote(cash, rate_a, 0, months, payoff)[3] - quote(cash, rate_b, fee, months, payoff)[3]


if __name__ == "__main__":
    import csv
    from pathlib import Path

    with Path(__file__).with_name("scenarios.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["net_advance", "annual_rate_a_pct", "annual_rate_b_pct", "fee_b_pct",
                         "term_months", "settled_after_payment", "cost_a", "cost_b", "saving_with_b"])
        for term in (12, 24, 36, 48, 60):
            for fee in (0.5, 1, 2, 3, 4):
                for month in range(1, term + 1):
                    cost_a = quote(100000, 9, 0, term, month)[3]
                    cost_b = quote(100000, 6.5, fee, term, month)[3]
                    writer.writerow([100000, 9, 6.5, fee, term, month, f"{cost_a:.2f}",
                                     f"{cost_b:.2f}", f"{cost_a-cost_b:.2f}"])
    for month in (6, 12, 18, 24, 36):
        print(month, round(saving(100000, 2, 36, month), 2))
    print("First cheaper settlement month", next(m for m in range(1, 37) if saving(100000, 2, 36, m)>0))
    print("First cheaper fully-held term", next(t for t in range(1, 121) if saving(100000, 2, t, t)>0))
