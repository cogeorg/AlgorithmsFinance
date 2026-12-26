import csv
from math import sqrt
from pathlib import Path
from statistics import median
from time import perf_counter

from pricers import grid_draws, normal_draws, price_call_mc, price_call_mc_sums


CASE = (100, 100, 0.04, 0.20, 1)
REFERENCE = 9.9251
SEED = 42
RANDOM_SIZES = (10, 100, 1_000, 10_000, 100_000, 1_000_000)
GRID_SIZES = RANDOM_SIZES[:-1]
PRICERS = (("sums", price_call_mc_sums), ("Welford", price_call_mc))
FIELDS = ("version", "m", "seed", "repeat", "phase", "seconds", "estimate", "standard_error")


def measure(sizes, seed, make_draws, pricers):
    rows = []
    for m in sizes:
        for repeat in range(1, 4):
            start = perf_counter()
            draws = list(make_draws(m))
            generation = perf_counter() - start
            # Both random pricers receive the same list. Alternate which runs first.
            order = pricers if repeat % 2 else pricers[::-1]
            for version, price in order:
                start = perf_counter()
                estimate, se = price(*CASE, draws)
                estimation = perf_counter() - start
                prefix = (version, m, seed, repeat)
                rows.append((*prefix, "generation", generation, None, None))
                rows.append((*prefix, "estimation", estimation, estimate, se))
                rows.append((*prefix, "total", generation + estimation, estimate, se))
            del draws
    return rows


def print_summary(rows):
    print("version,m,median_generation_s,median_estimation_s,median_total_s,"
          "median_total_us_per_path,estimate,standard_error,abs_error,sqrt_m_times_se")
    for version, sizes in (("sums", RANDOM_SIZES), ("Welford", RANDOM_SIZES),
                           ("grid", GRID_SIZES)):
        for m in sizes:
            group = [row for row in rows if row[:2] == (version, m)]
            generation, estimation, total = (
                median(row[5] for row in group if row[4] == phase)
                for phase in ("generation", "estimation", "total")
            )
            estimate, se = next(row[6:] for row in group if row[4] == "estimation")
            print(f"{version},{m},{generation:.7f},{estimation:.7f},{total:.7f},"
                  f"{1e6 * total / m:.4f},{estimate:.7f},{se:.7f},"
                  f"{abs(estimate - REFERENCE):.7f},{sqrt(m) * se:.4f}")


def main():
    warmup_draws = list(normal_draws(1_000, SEED))
    for _, price in PRICERS:
        price(*CASE, warmup_draws)
    price_call_mc(*CASE, grid_draws(1_000))

    rows = measure(RANDOM_SIZES, SEED, lambda m: normal_draws(m, SEED), PRICERS)
    rows += measure(GRID_SIZES, None, grid_draws, (("grid", price_call_mc),))
    with Path(__file__).with_name("benchmark.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(FIELDS)
        writer.writerows(rows)
    print_summary(rows)


if __name__ == "__main__":
    main()
