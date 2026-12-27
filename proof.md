---
kind: result
evidence_artifacts: [artifacts/ratio_rational.py, artifacts/ratio_beta.py]
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2611.11133v1.pdf","page":6,"sha256":"dd92e3787cadb31f0e33a968c38e9ab0b1414ce29df22ccbdbd26685edbc89fc"},{"url":"https://arxiv.org/pdf/2611.11133v1.pdf","page":15,"sha256":"dd92e3787cadb31f0e33a968c38e9ab0b1414ce29df22ccbdbd26685edbc89fc"},{"url":"https://arxiv.org/pdf/2611.11133v1.pdf","page":40,"sha256":"dd92e3787cadb31f0e33a968c38e9ab0b1414ce29df22ccbdbd26685edbc89fc"},{"url":"https://arxiv.org/pdf/2611.06896v1.pdf","page":23,"sha256":"f2b20fa97758c0f1a8c712b16eafdfe4b0ae208305d3327e4bf345d27f57b4e8"},{"url":"https://ics.uci.edu/~vazirani/KVV.pdf","page":6,"sha256":"aff74b2c2bae9ffe01891b66a988ff594504d35a1fa803e12ebbb759ecb0bf4a"}]
---

# A citable ratio of 0.556297

Huang, Patton, Yang and Zhao's *Online Correlated Exponential Clocks*, arXiv:2611.11133v1, was submitted on 8 November 2026. Theorem 2 rounds the ratio to three decimal places. Section 1.3 explicitly claims 0.556297 for Display Ads, and §5.4 proves the guarantee with the symbolic constant Γ⋆ throughout. Appendix B.2 evaluates that same constant. [Comparison on PDF p. 6](https://arxiv.org/pdf/2611.11133v1.pdf#page=6) · [Appendix B.2 on PDF p. 40](https://arxiv.org/pdf/2611.11133v1.pdf#page=40)

## Why the weighted theorem applies

The offline advertisers are known in advance. On each arrival, the algorithm sees the vector of nonnegative edge weights and assigns the arrival to at most one advertiser. Each advertiser contributes the largest weight it receives, with value zero for an empty set. Every fixed input sequence is allowed, and the benchmark is a maximum-weight matching on the complete input. This is exactly the model of Farhadi and Hajiaghayi. [Huang et al., §5](https://arxiv.org/pdf/2611.11133v1.pdf#page=15) · [Farhadi and Hajiaghayi, §1.1](https://arxiv.org/pdf/2611.06896v1.pdf#page=2)

Each advertiser has an independent stationary rate-9/2 Poisson generator. On an arrival, the algorithm water-fills fractional masses among the advertisers with the largest positive offers. These offers depend on the revealed weights and the maintained distributions. A mass determines the length of an interval on its advertiser's Poisson timeline. The first age in that interval, with randomized tie handling at the atom, generates an exponential clock with that mass as its rate. The smallest clock selects the integral recipient, with any unallocated mass available for disposal. [Generator, §3](https://arxiv.org/pdf/2611.11133v1.pdf#page=9) · [Allocation, §5.4](https://arxiv.org/pdf/2611.11133v1.pdf#page=18)

At each weight level, the proof tracks the advertiser's age distribution on histories still uncovered against fresh competitors. An arrival reaching that level uses a matching kernel. An arrival below it uses a gap kernel because it advances the generator without covering the level. Lemma 15 bounds the actual probability of remaining uncovered by the mass of this measure. Lemmas 18 and 19 pay for the changes in the dual variables on the two ranges of levels. Integrating over the levels recovers the expected heaviest assigned weight. Summing over arrivals gives
`E[ALG] ≥ Σᵢ αᵢ + Σⱼ βⱼ`. The offer rule enforces `αᵢ + βⱼ ≥ Γ⋆ wᵢⱼ` on every edge, and the nonnegative offline duals only increase. Sum these inequalities over a maximum-weight matching. Each dual variable appears at most once, giving `E[ALG] ≥ Γ⋆ OPT` for every finite instance. The constants used in this last inequality settle which digits can be cited for arbitrary weights. [Proof of Theorem 2, PDF pp. 18–19](https://arxiv.org/pdf/2611.11133v1.pdf#page=18)

## Exact check of the constant

Put λ = 9/2, μ = exp(−λ), d = 1 + λ + μ, and let

```text
I     = ∫₀∞ exp(−dt) exp(−λ exp(−λt)) dt
h     = μ + dλI
Γ(0)  = h/(1+h)
Γ⋆    = [1 − (1−μ)Γ(0)]/(1+μ).
```

These are the closed formulas of Appendix B.2. The authors display Γ⋆ = 0.5562978694962254765482117855…. [Appendix B.2, PDF p. 40](https://arxiv.org/pdf/2611.11133v1.pdf#page=40)

The first check uses rational arithmetic. For nonnegative z, Taylor's theorem bounds exp(−z) between its degree-55 and degree-56 partial sums. Apply these bounds first to μ, obtaining two rational bounds for d. The integral decreases in d. At each appropriate endpoint, integrate the Taylor bound for exp(−λ exp(−λt)) against exp(−dt). Term k integrates to (−λ)ᵏ/[k! (d+kλ)]. Monotonicity of h/(1+h) and outward bounds on the final quotient give

```text
0.556297869496225 ≤ Γ⋆ ≤ 0.556297869496226.
```

The second program substitutes u = exp(−λt) and sets b = d/λ. Expanding exp(λ(1−u)) in nonnegative terms permits termwise integration on [0,1]. The beta integral gives I = (μ/λ) Σ tₖ, where t₀ = 1/b and tₖ₊₁/tₖ = λ/(b+k+1). After t₆₄ every ratio is at most r = λ/(b+65) < 1, so the omitted sum is at most t₆₄ r/(1−r). The program encloses the operations at 192-bit Arb precision and directly tests a rational threshold. Both programs accept 0.556297 and reject 0.56. [Rational checker](artifacts/ratio_rational.py) · [Positive-series checker](artifacts/ratio_beta.py)

The rate and potential also have to satisfy the weighted accounting lemma. The authors' verifier covers the entire request interval [0,1]. It checks 128 intervals on [0,1/10] via the second derivative of a residual lower bound, and 144 intervals on [1/10,1] via monotone kernel bounds. Finite age-cell bounds and the reachable-measure inequality extend these checks to the continuous state space. Only the independent scalar calculations are included here. The analytical lemmas are used from the cited paper. [Appendix B.6](https://arxiv.org/pdf/2611.11133v1.pdf#page=44)

## Re-verification of the incumbent

Farhadi and Hajiaghayi use a discrete geometric-age tournament with 1,000 candidate draws, reset probability 9/2000, pooling boundary 20 and age cap 2,500. Their Table 1 gives a strict ideal lower bound of 0.55619680. After the three implementation allowances, §7.3 explicitly gives the strict finite lower bound 0.556195789. The authors' exact rational score checker and the separate 256-bit integer-interval score checker agree on the headline threshold. Their all-multiplicity tournament checker passed each r from 2 through 999, using 30,105 chords plus the small-threshold bounds. The singleton condition is analytical. The auxiliary 500-candidate row also passed, with 498 multiplicities and 12,915 chords. [Farhadi and Hajiaghayi, §7.3](https://arxiv.org/pdf/2611.06896v1.pdf#page=23) · [Independent score check](certificate/farhadi/verify_score_bounds.py)

## Upper bound

Karp, Vazirani and Vazirani's Theorem 2 bounds the expected matching size of any randomized online algorithm by n(1−1/e)+o(n) on their distribution of unit-weight triangular instances with a perfect matching. To transfer this to free disposal, simulate any proposed weighted algorithm on those unit weights. Keep its first assignment to each offline vertex and discard its repeat assignments, while still simulating its internal state. On every realization this is an ordinary online matching of exactly the same value. A uniform guarantee greater than 1−1/e would therefore contradict Theorem 2 as n grows. A distribution fixed independently of the algorithm's coins suffices. [KVV, Theorem 2, PDF p. 6](https://ics.uci.edu/~vazirani/KVV.pdf#page=6)

The search found no tighter upper bound for this model. Farhadi and Hajiaghayi's triangular tightness theorem concerns their particular ideal algorithm. The optimal ratio and a guarantee of 0.56 remain open in the checked literature. [Farhadi and Hajiaghayi, Theorem 15](https://arxiv.org/pdf/2611.06896v1.pdf) · [Search record](review/sources.md)
