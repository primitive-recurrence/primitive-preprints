# A twenty-stage conjecture and an exact square-depth bound

**Primitive Research | Technical note v0.1 | 10 December 2026**

**Status:** Theorem for a specified arithmetic circuit; conjectural extension to arbitrary SAT. This is not a proof of P = NP, a proof that 20 is optimal for SAT, or a Millennium Prize submission.

## 1. Question

Joshua Lee Pritchard's proposed "God's number" of 20 motivates a precise question: can arbitrary Boolean satisfiability be decided in at most twenty uniformly constructible stages whose total bit cost is polynomial in the encoded input length? This note distinguishes that conjecture from a restricted result for which matching upper and lower bounds can be proved.

## 2. Exact restricted theorem

For an integer P >= 1, put

    H_P(z) = product_{i=1}^P (1 - z_i^2).

Consider circuits over the rationals with affine maps, parallel coordinatewise squaring layers, and affine readout. Width and affine fan-in are unrestricted. The input is already supplied; the output is the exact polynomial, or its exact values on {-1,0,1}^P. The minimum number of sequential square layers is

    D(P) = ceil(log2(2P)) = 1 + ceil(log2(P)).

**Lower bound (polynomial).** Inputs have total degree one. Affine maps do not increase degree, and a square layer at most doubles degree. Hence depth d gives degree at most 2^d. The coefficient of product_i z_i^2 in H_P is (-1)^P, so H_P has degree 2P. Thus d >= ceil(log2(2P)).

**Lower bound (grid).** Reduce any polynomial representing the prescribed values using z_i^3 = z_i. This preserves its grid values and never increases total degree. The resulting polynomial has individual degrees at most two. Such a polynomial is uniquely determined by its values on the full ternary grid, by repeated one-variable interpolation at -1, 0, 1. Therefore the reduced polynomial must equal H_P, again requiring total degree at least 2P before reduction.

**Upper bound.** In one square layer compute each 1-z_i^2. Combine two available values u,v with one further square layer, using

    u v = ((u+v)^2 - (u-v)^2)/4.

A balanced binary multiplication tree, padding with the constant one if necessary, needs ceil(log2(P)) additional square layers. The number of square gates is O(P). This attains the lower bound. The construction does not impose ternary affine coefficients.

**Twenty-stage corollary.** D(P) <= 20 exactly when P <= 524288. D(P) = 20 exactly when 262144 < P <= 524288. For larger P the same unrestricted-input exact-product problem needs more than twenty square layers. This is a channel-count bound, not a bound on solving arbitrary SAT. A threshold decision, a different operation model, or a restricted input distribution can have a different minimum.

## 3. Proposed bridge to SAT

Let F be an arbitrary encoded 3-CNF, with length N in bits. A sufficient hypothesis for P = NP is the existence of a single uniform deterministic algorithm that constructs and executes at most twenty stages and correctly outputs SAT(F) for all F, with the *total* bit cost (including compilation, operand lengths, all parallel work, readout and any fallback) bounded by a fixed polynomial in N. Correctness must cover UNSAT as well as SAT. Under this hypothesis SAT is in P; 3-SAT is NP-complete, so P = NP.

This implication is elementary. The hypothesis itself is not established by the theorem in section 2. A bounded number of parallel stages does not imply a polynomial total number of operations: parallel evaluation of all 2^n assignments of an n-variable formula is a counterexample to that inference. Similarly, computing a constraint's value on an already supplied assignment is not the same as finding whether an accepting assignment exists.

## 4. Exact compatibility obligation

For a split of a formula into two pieces with shared Boolean separator b and disjoint private variables x,y, define R(b) = exists x F_1(b,x) and S(b) = exists y F_2(b,y). Then the combined formula is satisfiable if and only if exists b [R(b) and S(b)]. This follows in both directions by restricting a witness or joining the two compatible witnesses. Separate existential answers for the pieces are insufficient: a piece requiring b=0 and another requiring b=1 each has a witness, but their conjunction does not.

An unrestricted exact fixed-length summary of a k-bit boundary which answers compatibility against every possible future boundary relation needs at least 2^k bits in the worst case. There are 2^(2^k) possible relations; any two distinct relations can be distinguished by testing a singleton assignment in their symmetric difference. Consequently the summary must be injective across that domain. This is not a lower bound against every SAT algorithm, and it does not exclude exploiting structure, formula size or restricted query classes.

The open obligation is to produce the actual twenty-stage compiler, specify each stage and its output invariant, prove correctness under arbitrary composition, and bound total bit work for every input. The 20-stage proposal is falsified if a required stage incurs superpolynomial work in the claimed algorithm; that would not establish P != NP.

## 5. Small exact replay

The following standard-library Python check tests the constructive identity on every ternary input through P=8, verifies its claimed square-layer count, and checks the one-bit compatibility counterexample. The universal depth theorem rests on the written proof, not finite testing.

```python
from itertools import product
from math import prod

def network(z):
    a = [1 - t*t for t in z]
    depth = 1
    while len(a) > 1:
        if len(a) % 2:
            a.append(1)
        b = []
        for u, v in zip(a[::2], a[1::2]):
            t = (u+v)**2 - (u-v)**2
            assert t % 4 == 0
            b.append(t//4)
        a = b
        depth += 1
    return a[0], depth

count = 0
for p in range(1, 9):
    for z in product((-1, 0, 1), repeat=p):
        assert network(z) == (prod(1-t*t for t in z), 1+(p-1).bit_length())
        count += 1
assert count == 9840
assert bool({0}) and bool({1}) and not ({0} & {1})
print("9840 exact grid checks; incompatible one-bit boundary rejected")
```

## 6. Research context

For related Primitive finite reconstruction and constraint results, see [The Missing Bit](../missing-bit/README.md). For the precise general complexity target, see Stephen Cook's [Clay problem statement](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf).

The restricted theorem uses standard degree and interpolation arguments. No priority claim, formal proof-assistant verification, or general SAT speedup is made here. This is a public research note inviting scrutiny of the proposed bridge, not peer-reviewed publication.
