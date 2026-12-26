# Project 9 Research Paradigm and Experimental Design

## Paradigm

This is a **post-positivist, quantitative computational experiment**. Kernel
latency, throughput, memory traffic, lane use, and solver time are measured
under a controlled software/hardware configuration. The claims are empirical
and bounded: they describe the tested matrices and GPU, not every sparse
matrix or accelerator.

The design is a **paired, repeated-measures benchmark**. Each matrix is the
block; every eligible kernel processes the same canonical CSR matrix and
deterministic input vector. Kernel order is shuffled using a recorded
run-specific seed derived from a fixed protocol seed and the unique run ID,
so sessions do not repeat one fixed execution order.
Each full benchmark session is a replication block. The 100 CUDA-event samples
within a session estimate short-term timing variation; they are not 100
independent hardware or session replications.

## Research questions and v2.1 pre-specified hypotheses

1. **RQ1:** How do row-length distribution and storage regularity relate to
   SpMV latency for CSR scalar, CSR vector, ELL, SELL-C-sigma, merge-path CSR,
   and cuSPARSE?
2. **RQ2:** Do padding and setup costs explain when ELL/SELL-C-sigma are useful?
3. **RQ3:** Does an isolated SpMV improvement translate into a faster complete
   conjugate-gradient solve?

These directional hypotheses are specified in the v2.1 protocol before final
data collection. Each run records the protocol hash. They were specified after
the v1 pilot, so they are not preregistered hypotheses for the historical v1
data; they are also not externally registered:

- **H1 (load balance):** as row-length CV rises, CSR vector and merge-path CSR
  will have lower latency relative to CSR scalar.
- **H2 (regularization):** ELL/SELL-C-sigma latency and break-even reuse count
  will depend on both padding and conversion cost; lower padding alone will
  not guarantee a faster kernel.
- **H3 (solver integration):** a lower isolated SpMV latency will not
  necessarily reduce CG end-to-end time because reductions, vector updates,
  synchronization, setup, and iteration count remain.

These are directional research hypotheses, not claims already confirmed by
the v1 data. Do not change them after seeing v2 timings; report contrary
results as findings.

## Variables and unit of analysis

| Role | Variables |
|---|---|
| Independent | Kernel/format; matrix row-length CV, maximum row length, NNZ, size, padding ratio; reuse count |
| Dependent | Per-call latency; GFLOP/s; effective bandwidth with its byte model stated; profiler DRAM bytes/bandwidth where collected; useful-lane fraction; setup cost; CG iterations, residual, and wall time |
| Controlled | Matrix values/structure, input vector and seed, float64 precision, GPU model, CUDA/cuSPARSE/CuPy versions, launch size, warmups, samples, launches per sample, output-buffer reuse |
| Blocking factors | Matrix identity and run/session identity |

The primary observation is the **matrix × method × session** result. For
method comparisons, calculate cuSPARSE/custom speedup within each matrix and
session first. Summarize per-session geometric-mean speedup and win count;
then show the range across sessions. Do not calculate uncertainty as though
the within-session event samples were independent session-level observations.

## Sampling and classification rules

Use ten real SuiteSparse matrices with four balanced, four irregular, and two
structured selections. These are study strata, not universal taxonomies:

- Balanced: row-length coefficient of variation (CV) <= 0.25.
- Irregular: CV >= 0.50.
- Structured: catalog evidence for a spatial/grid/stencil/finite-element
  pattern plus a recorded human review of its sparsity plot. Structured takes
  priority over the CV strata.
- Matrices with 0.25 < CV < 0.50 are not assigned to the balanced/irregular
  strata.

Use a fixed source hash and a separate canonical sparsity-pattern hash. Reject
duplicate patterns in the broad research sample, and sample across at least
five SuiteSparse groups. The course-focused `fixed_hb_v1_cohort` mode instead uses
`HB/bcsstk08`, `HB/bcsstk21`, `HB/bcsstk27`, `HB/bcsstk28`,
`HB/bcsstk33`, `HB/bcsstm13`, `HB/bcsstm25`, `HB/bcsstm27`,
`HB/beacxc`, and `HB/beause`. These ten all belong to group HB. In addition,
`HB/bcsstk27` and `HB/bcsstm27` have distinct values but identical sparsity
patterns, so the set has nine unique patterns. Fixed-HB mode permits only this
known duplicate; it does not meet the broad pattern- or group-diversity
criteria, and conclusions must be bounded to this fixed cohort. Record group,
domain evidence, dimensions, NNZ, row statistics, and download date. Select
and lock the corpus before timing.

## Protocol and analysis

1. Select the candidate matrices using metadata and matrix properties before
   timing; preserve the candidate manifest, source/pattern hashes, and
   selected-matrix spy plots. Exploratory timings are used only to inform CG
   method preselection, not to change matrix inclusion based on performance.
2. Lock the matrix manifest, spy-review evidence, and two CG kernel choices
   before either final measurement session.
3. Validate each implementation against both SciPy and cuSPARSE, including
   empty rows, long rows, row boundaries across merge-path warps, and all
   final matrices.
4. Warm up each method, shuffle method order deterministically per matrix and
   independently by session, record 100 CUDA-event samples of three launches
   each, and keep setup,
   conversion, upload, first-call, and repeated execution costs distinct.
5. Report raw samples, medians, IQRs, means, standard deviations, per-session
   speedups, and session ranges. Do not discard outliers without a rule fixed
   before measurement.
6. Report modeled effective bandwidth as modeled bytes divided by latency and
   label it an estimate. Where supported, collect actual DRAM-byte/throughput
   and warp-execution metrics with a hardware profiler and report those
   separately. Never call a model or static lane calculation a hardware
   counter.
7. Compare preselected custom SpMV and cuSPARSE in CG on at least two
   numerically screened SPD matrices. In exploratory mode, prioritize smaller
   eligible dimensions and lock only matrices for which both methods reach
   the declared true-residual tolerance within the iteration cap. Report true
   residuals, iteration counts, total SpMV time, setup, and complete solve
   time. A matrix that is SPD but does not converge within that cap is not a
   valid CG selection for this run.
8. Produce the full matrix-by-method result table and a format-selection guide
   whose recommendations cite the tested matrix evidence and explicitly state
   the scope limitation.
9. Run the acceptance gate before treating a session as complete. The gate requires every required
   method to be measured and correct for every final matrix, and both CG
   implementations to converge with recomputed true residual <= \(10^{-8}\).
   It records notebook, protocol, helper, and CUDA-source fingerprints in the
   environment JSON alongside the raw results.

## Research integrity and reproducibility

Keep exploratory data, v1 output, and v2.1 final output in separate directories.
Preserve failed and skipped cases, logs, manifests, code version, environment
metadata, and profiler exports. The paired speedup is descriptive; with only
two cloud sessions, do not claim population-level statistical significance.
Archive raw data and executable code at a stable public location before
submission. The manuscript must disclose unavailable profiler counters or
failed hypotheses rather than replacing them with invented values.
