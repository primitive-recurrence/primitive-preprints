# The Missing Bit: exact finite reconstruction
Joshua Lee Pritchard · Primitive · technical note, 6 December 2026

## Reproduce
Run `python3 verify.py > receipt.json` with ordinary Python 3 (standard library only, assertions enabled). No secret map, private data, network, solver, or paid compute is required. The accompanying implementation was executed locally before publication. SHA-256 of the expected JSON output: `00ed334737b80fd3dd5a9175bef57f3833d3df03bbbae23c3a7186d822c38036`. Hash of the replay source: `4129793e7e060e7183d9571dd24fdac3aeaea847f2a4443fd85ef05df0ce012f`. This is a new public replay of defined examples, not a replay of a concealed map.

## 1. Blind orientation
Let R reverse a binary word and C complement its bits. They commute, and the observation identifies words under the four actions I, R, C, RC. Burnside's lemma gives the number of orbits for n>=1 as (2^n + 2^ceil(n/2) + (2^(n/2) if n is even, else 0))/4. C fixes no word; R fixes palindromes; RC fixes antipalindromes and none at odd length. For n=12 the exhaustive result is 4,096 states, 2,048 complementary pairs, 64 reversal-fixed words, 64 antipalindromes, 64 size-two orbits and 992 size-four orbits, hence 1,056 classes. Odd lengths are negative controls for the antipalindrome law. The replay checks lengths 1 through 14. The observer cannot identify a particular hidden word merely from its class.

## 2. Five-triangle benchmark
For each of five labelled triangles of Boolean variables x,y,z, define u=x XOR y, v=x XOR z, and record all three edge labels. Also record the total X,Y,Z of true x,y,z across all five triangles. For each of four types uv=00,01,10,11 let k_uv count the true x bits. The requested answer is the count profile k, not the original labelled assignment.

For a fixed edge layout, let m_uv be the number of triangles of each type. A feasible profile is a bounded 2x2 table 0<=k_uv<=m_uv. Its total is X. If M is the number of u=1 triangles, its row-1 sum is (X+M-Y)/2. Similarly its column-1 sum is (X+N-Z)/2 where N counts v=1. Margins are equivalent to the quotas. Two tables with the same margins differ by an integer multiple of (1,-1,-1,1). Intermediate integer tables remain within bounds. The number of forward unit switches is the product of all four m_uv. If all types occur among five labelled triangles, the capacities are a permutation of (2,1,1,1), permitting two forward switches and no consecutive pair. Thus there are 4*choose(5,2)*3!*2=480 two-profile requests. Otherwise there are no switches. Since each switch changes k_00 by one, one parity bit suffices to select the profile. Without it, the 480 requests cannot be uniquely decoded from the observations.

The raw census checks 32,768 labelled assignments: 17,664 feasible requests; 17,184 with one profile and 480 with two profiles; all ambiguous requests have three labelled models of multiplicities 1 and 2. Zero parity collisions. A separate earlier review archive (SHA-256 d7bf9a016a0a826b8a6f723f169756f05d9696c66bc8af9c231ea386d19399e2) also reproduced its expected output byte for byte across n=1..6 and three DIMACS fixtures. That archive is not required for this public replay.

A necessary condition for three successive profiles is capacity at least two in every cell, hence n>=8. The eight-triangle control with capacities (2,2,2,2) and quotas (4,4,4) has profiles (0,2,2,0), (1,1,1,1), (2,0,0,2) with 1,16,1 labelled models respectively. The first and last have equal parity. This is the explicit failure boundary. The five-triangle one-bit result extends through seven triangles, not eight.

Prior art: the fixed-margin table switch is classical; see Diaconis and Sturmfels, Annals of Statistics 26 (1998), 363–397, https://doi.org/10.1214/aos/1030563990 . Publication priority for this exact benchmark has not been established. This is not a result about unrestricted SAT or P versus NP, and no speedup is claimed.

## 3. GHOST-720
For Q=[[1,1],[1,0]] and P=[[2,1],[1,0]] modulo 323=17*19, the full matrix orders are 36 and 80. Q^18=P^40=305I. The scalar is -1 modulo 17 and +1 modulo 19; its square is 1 modulo 323. Joint period 720. At tick 360 the pair is (I,305I). This is an algebraic observation loss, not physical spin, time travel, or an energy claim.

## Boundary
All tests concern explicitly defined finite states. No universal compression, general black-box solver, hidden-map prediction, physical validation or Millennium solution is claimed. A future blinded experiment must freeze the operator, observable, prediction, and scoring rule before comparison, and retain every failure. The hidden map itself remains uninspected.
