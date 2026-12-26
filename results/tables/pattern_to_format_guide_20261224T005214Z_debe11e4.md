# Measured pattern-to-format guide

Run: `20261224T005214Z_debe11e4` | GPU: `Tesla T4` | study version: `2.1`.

This guide is generated only from completed measurements in this run. It identifies the fastest tested custom configuration for each matrix and compares it with cuSPARSE. It is specific to this corpus, GPU, software stack, and measured implementation; it is not a universal format recommendation. Bandwidth and useful-lane values elsewhere in this notebook are analytical estimates, not hardware-profiler counters.

## Fastest tested custom configuration per matrix

| Matrix | Group | Pattern category | Row-length CV | Fastest custom configuration | Custom median (ms) | cuSPARSE (ms) | Custom speedup | Fastest overall method |
|---|---|---|---:|---|---:|---:|---:|---|
| HB/bcsstk08 | HB | irregular | 1.7465 | csr_vector | 0.0147093 | 0.0539147 | 3.6653x | csr_vector |
| HB/bcsstk21 | HB | balanced | 0.1527 | ell | 0.009568 | 0.0473387 | 4.9476x | ell |
| HB/bcsstk27 | HB | structured | 0.2136 | csr_vector | 0.014944 | 0.050192 | 3.3587x | csr_vector |
| HB/bcsstk28 | HB | balanced | 0.1949 | ell | 0.0252267 | 0.0576267 | 2.2844x | ell |
| HB/bcsstk33 | HB | structured | 0.2378 | ell | 0.054512 | 0.0826613 | 1.5164x | ell |
| HB/bcsstm13 | HB | irregular | 1.5332 | csr_vector | 0.014304 | 0.049296 | 3.4463x | csr_vector |
| HB/bcsstm25 | HB | balanced | 0.0000 | csr_scalar | 0.00824533 | 0.0513973 | 6.2335x | csr_scalar |
| HB/bcsstm27 | HB | balanced | 0.2136 | csr_vector | 0.012288 | 0.0512 | 4.1667x | csr_vector |
| HB/beacxc | HB | irregular | 1.2589 | csr_vector | 0.0129333 | 0.044096 | 3.4095x | csr_vector |
| HB/beause | HB | irregular | 1.4379 | csr_vector | 0.012384 | 0.044432 | 3.5879x | csr_vector |

## Category-level winners in this run

Counts indicate how many matrices in each category had each family as their fastest tested custom configuration; exact ties use lexicographic method-name ordering.

| Category | Format family | Matrix wins |
|---|---|---:|
| balanced | csr_scalar | 1 |
| balanced | csr_vector | 1 |
| balanced | ell | 2 |
| irregular | csr_vector | 4 |
| structured | csr_vector | 1 |
| structured | ell | 1 |

Use the per-matrix CSV for all family medians and exact configuration names. Do not generalize beyond these measurements.
