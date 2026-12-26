# Measured pattern-to-format guide

Run: `20261224T005417Z_28f8bec6` | GPU: `Tesla T4` | study version: `2.1`.

This guide is generated only from completed measurements in this run. It identifies the fastest tested custom configuration for each matrix and compares it with cuSPARSE. It is specific to this corpus, GPU, software stack, and measured implementation; it is not a universal format recommendation. Bandwidth and useful-lane values elsewhere in this notebook are analytical estimates, not hardware-profiler counters.

## Fastest tested custom configuration per matrix

| Matrix | Group | Pattern category | Row-length CV | Fastest custom configuration | Custom median (ms) | cuSPARSE (ms) | Custom speedup | Fastest overall method |
|---|---|---|---:|---|---:|---:|---:|---|
| HB/bcsstk08 | HB | irregular | 1.7465 | csr_vector | 0.015664 | 0.0839147 | 5.3572x | csr_vector |
| HB/bcsstk21 | HB | balanced | 0.1527 | csr_scalar | 0.0135573 | 0.0925493 | 6.8265x | csr_scalar |
| HB/bcsstk27 | HB | structured | 0.2136 | csr_vector | 0.0150187 | 0.053296 | 3.5487x | csr_vector |
| HB/bcsstk28 | HB | balanced | 0.1949 | ell | 0.0252587 | 0.0567733 | 2.2477x | ell |
| HB/bcsstk33 | HB | structured | 0.2378 | ell | 0.0599893 | 0.0972693 | 1.6214x | ell |
| HB/bcsstm13 | HB | irregular | 1.5332 | csr_vector | 0.0164107 | 0.066368 | 4.0442x | csr_vector |
| HB/bcsstm25 | HB | balanced | 0.0000 | ell | 0.010032 | 0.052192 | 5.2026x | ell |
| HB/bcsstm27 | HB | balanced | 0.2136 | csr_vector | 0.014336 | 0.05408 | 3.7723x | csr_vector |
| HB/beacxc | HB | irregular | 1.2589 | csr_vector | 0.0145173 | 0.056656 | 3.9026x | csr_vector |
| HB/beause | HB | irregular | 1.4379 | csr_vector | 0.0140373 | 0.0504373 | 3.5931x | csr_vector |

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
