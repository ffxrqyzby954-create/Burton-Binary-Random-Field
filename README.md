# A tail-deterministic binary field with independent separated half-spaces

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Binary_Random_Field.pdf) · [LaTeX source](Binary_Random_Field.tex) · [Finite checks](check_field.py)

AI-assisted research preprint. It has not undergone independent peer review.

## Robert Burton’s question

[Bradley (1994)](https://doi.org/10.1090/S0002-9939-1994-1219721-3) obtained a stationary real-valued field in Theorem 1 and a nonstationary two-state field in Proposition 1. Robert Burton asked whether the two properties could hold **simultaneously with stationarity and just two symbols**. See [Bradley (2005), Question 10, pages 135–136](https://arxiv.org/pdf/math/0511078#page=30).

## Result

Theorem 1 constructs a strictly stationary field of fair bits on the integer lattice of every dimension at least two.

- Delete any coordinate hyperplane. The two open half-spaces on opposite sides are independent.
- Delete any finite set. The remaining observations determine every deleted bit almost surely.

The half-spaces in the question are perpendicular to the coordinate axes. Independence of arbitrary sets at distance two would contradict the second property.

## Construction

A 4-by-4 pattern identifies sites where flipping one bit leaves all marks unchanged. Lemma 3 uses such flips to cancel every term involving a square through a missing line. This gives consistent finite-dimensional laws. Lemma 4 chooses deterministic parity supports by counting the possible overlaps across all smaller scales. Lemma 5 gives a lower bound on the chance that an outside parity equation can recover a given site.

## Verification

With TeX Live and Python 3, run

~~~sh
pdflatex -halt-on-error Binary_Random_Field.tex
pdflatex -halt-on-error Binary_Random_Field.tex
python3 check_field.py
~~~

The script checks 32 local pattern overlaps, 4,672 candidate displacements, 2,667 triangular maps and a finite marginalization example. The existence proof chooses supports by the probabilistic method. The script does not sample the infinite field or verify the asymptotic counting argument.

**MSC 2020** 60G60, 60G10, 37A25, 60E15

**Keywords** Robert Burton, Bradley Question 10, stationary random field, two-state random field, lattice half-space one-dependence, tail sigma-field, tail determinism, Bernoulli marginals, parity.
