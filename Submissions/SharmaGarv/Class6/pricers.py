from math import exp, log, sqrt
from random import Random
from statistics import NormalDist


def normal_draws(m, seed):
    rng = Random(seed)
    inverse_cdf = NormalDist().inv_cdf
    for _ in range(m):
        u = rng.random()
        while u == 0.0:
            u = rng.random()
        yield inverse_cdf(u)


def grid_draws(m):
    inverse_cdf = NormalDist().inv_cdf
    for i in range(m):
        yield inverse_cdf((i + 0.5) / m)


def _validate_parameters(S0, K, sigma, T):
    if not (S0 > 0 and K > 0 and sigma > 0 and T > 0):
        raise ValueError("S0, K, sigma, and T must be positive")


def _discounted_payoffs(S0, K, r, sigma, T, draws):
    _validate_parameters(S0, K, sigma, T)
    drift = (r - 0.5 * sigma**2) * T
    diffusion = sigma * sqrt(T)
    discount = exp(-r * T)
    for z in draws:
        terminal_price = S0 * exp(drift + diffusion * z)
        yield discount * max(terminal_price - K, 0.0)


def price_call_mc_sums(S0, K, r, sigma, T, draws):
    m = 0
    total = total_squares = 0.0
    for m, payoff in enumerate(_discounted_payoffs(S0, K, r, sigma, T, draws), 1):
        total += payoff
        total_squares += payoff * payoff
    if m < 2:
        raise ValueError("at least two draws are required")
    estimate = total / m
    # Subtracting nearly equal terms can produce a negative roundoff residue.
    squared_deviations = max(0.0, total_squares - m * estimate**2)
    return estimate, sqrt(squared_deviations / (m - 1) / m)


def price_call_mc(S0, K, r, sigma, T, draws):
    m = 0
    mean = squared_deviations = 0.0
    for m, payoff in enumerate(_discounted_payoffs(S0, K, r, sigma, T, draws), 1):
        delta = payoff - mean
        mean += delta / m
        squared_deviations += delta * (payoff - mean)
    if m < 2:
        raise ValueError("at least two draws are required")
    return mean, sqrt(squared_deviations / (m - 1) / m)


def black_scholes_call(S0, K, r, sigma, T):
    _validate_parameters(S0, K, sigma, T)
    diffusion = sigma * sqrt(T)
    d1 = (log(S0 / K) + (r + 0.5 * sigma**2) * T) / diffusion
    d2 = d1 - diffusion
    cdf = NormalDist().cdf
    return S0 * cdf(d1) - K * exp(-r * T) * cdf(d2)
