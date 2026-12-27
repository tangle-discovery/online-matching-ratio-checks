"""Rational enclosures of Appendix B.2 of Huang, Patton, Yang and Zhao."""
import argparse
from fractions import Fraction as Q
from math import factorial


def exp_sum(x, degree):
    return sum(x**k / factorial(k) for k in range(degree + 1))


def integrated_sum(rate, decay, degree):
    return sum((-rate)**k / (factorial(k) * (decay + k * rate))
               for k in range(degree + 1))


def enclose():
    rate = Q(9, 2)
    # Odd/even Taylor polynomials bound exp(-z) below/above for z >= 0.
    mu_lo, mu_hi = (exp_sum(-rate, k) for k in (55, 56))
    d_lo, d_hi = 1 + rate + mu_lo, 1 + rate + mu_hi
    # I decreases with d. Integrate each bounding Taylor polynomial exactly.
    i_lo = integrated_sum(rate, d_hi, 55)
    i_hi = integrated_sum(rate, d_lo, 56)
    if not (0 < mu_lo <= mu_hi < 1 and 0 < i_lo <= i_hi):
        raise ArithmeticError("invalid Taylor enclosure")
    # Gamma(0) = h/(1+h), increasing in h.
    h_lo, h_hi = mu_lo + d_lo*rate*i_lo, mu_hi + d_hi*rate*i_hi
    zero_lo, zero_hi = h_lo/(1+h_lo), h_hi/(1+h_hi)
    lo = (1 - (1-mu_lo)*zero_hi) / (1+mu_hi)
    hi = (1 - (1-mu_hi)*zero_lo) / (1+mu_lo)
    if not 0 < lo <= hi < 1:
        raise ArithmeticError("invalid competitive ratio enclosure")
    return lo, hi


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--threshold", type=Q, default=Q("0.556297"))
    target = parser.parse_args().threshold
    lower, upper = enclose()
    places = 15
    scale = 10**places
    print(f"{(lower*scale).__floor__()}/{scale} <= Gamma_star <= "
          f"{(upper*scale).__ceil__()}/{scale}")
    if lower <= target:
        raise SystemExit(f"Threshold {target} not certified")
    print(f"RATIONAL PASS: Gamma_star > {target}")
