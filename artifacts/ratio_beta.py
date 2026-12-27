"""Independent positive-series evaluation of the OCEC potential by beta integrals."""
import argparse
from fractions import Fraction
from flint import arb, ctx, fmpq


def enclose():
    ctx.prec = 192
    rate = arb(9) / 2
    mu = (-rate).exp()
    d = 1 + rate + mu
    b = d / rate
    # With u = exp(-rate*t), expand exp(rate*(1-u)) in positive terms.
    term = 1/b
    total = term
    for k in range(1, 65):
        term = term * rate / (b+k)
        total += term
    next_ratio = rate / (b+65)
    if not (0 < next_ratio and next_ratio < 1):
        raise ArithmeticError("geometric tail bound unavailable")
    tail = term * next_ratio / (1-next_ratio)
    integral = (mu/rate) * (total + arb(0).union(tail))
    # Substitute Gamma(0)=1-1/(1+mu+d*rate*integral) into Gamma_star.
    return (mu + (1-mu)/(1+mu+d*rate*integral))/(1+mu)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--threshold", type=Fraction, default=Fraction("0.556297"))
    target = parser.parse_args().threshold
    enclosure = enclose()
    print(f"Gamma_star in {enclosure}")
    if not enclosure > arb(fmpq(target.numerator, target.denominator)):
        raise SystemExit(f"Threshold {target} not certified")
    print(f"BETA PASS: Gamma_star > {target}")
