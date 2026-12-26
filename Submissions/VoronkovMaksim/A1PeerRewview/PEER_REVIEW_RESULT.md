# Assignment 1 peer review — Maurice Bonacker and Zeynep Erten

## Median replay time and relative runtime

**The headline is the median across seeds 42–44 of each seed’s five-run median**, in seconds. Same input, scenario and event count for each implementation. A dash means at least one seed did not finish five runs. Relative time `Maurice / Zeynep`: **1.20× means Maurice took 20% longer; 0.80× means he took 20% less time.** No factor is inferred for stopped runs.

Maurice has two B variants: sorted price levels (**B-S**) and heap (**B-H**). Zeynep has one B.

| Events | Workload | Maurice A | Maurice B-S | Maurice B-H | Zeynep A | Zeynep B | A: M / Z | B-S / Z | B-H / Z |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 10,000 | buildup | 8.9636 | 0.0336 | 0.0346 | — | 0.0499 | — | 0.67× | 0.69× |
| 10,000 | crowded | 9.4663 | 0.0293 | 0.0304 | 6.7141 | 0.0446 | 1.41× | 0.66× | 0.68× |
| 10,000 | mixed | 1.1643 | 0.0344 | 0.0354 | 0.9491 | 0.0488 | 1.23× | 0.71× | 0.73× |
| 10,000 | sweep | 9.6529 | 0.0368 | 0.0367 | 4.7603 | 0.0378 | 2.03× | 0.97× | 0.97× |
| 10,000 | cancel_churn | 0.0100 | 0.0126 | 0.0140 | 0.0176 | 0.0213 | 0.57× | 0.59× | 0.66× |
| 100,000 | buildup | — | 0.2146 | 0.2203 | — | 0.3847 | — | 0.56× | 0.57× |
| 100,000 | crowded | — | 0.1932 | 0.1906 | — | 0.3385 | — | 0.57× | 0.56× |
| 100,000 | mixed | — | 0.1977 | 0.2053 | — | 0.3427 | — | 0.58× | 0.60× |
| 100,000 | sweep | — | 0.2308 | 0.2437 | — | 0.4405 | — | 0.52× | 0.55× |
| 100,000 | cancel_churn | 0.0942 | 0.1302 | 0.1370 | 0.1809 | 0.2263 | 0.52× | 0.58× | 0.61× |

Headline factors are ratios of the two scenario-level medians. They are not necessarily the median of the seed-specific ratios.

A repetition hit its time limit before five results were available: zeynep_A, buildup, 10,000 events, seed 44 (3/5 completed). No five-run median is reported for that configuration.

### Within each submission: A / B median-time factors

Values above 1× mean B was faster; values below 1× mean A was faster.

| Events | Workload | Maurice A / B-S | Maurice A / B-H | Zeynep A / B |
|---:|---|---:|---:|---:|
| 10,000 | buildup | 266.73× | 258.93× | — |
| 10,000 | crowded | 322.97× | 311.57× | 150.44× |
| 10,000 | mixed | 33.82× | 32.93× | 19.47× |
| 10,000 | sweep | 262.37× | 263.04× | 126.08× |
| 10,000 | cancel_churn | 0.79× | 0.71× | 0.82× |
| 100,000 | buildup | — | — | — |
| 100,000 | crowded | — | — | — |
| 100,000 | mixed | — | — | — |
| 100,000 | sweep | — | — | — |
| 100,000 | cancel_churn | 0.72× | 0.69× | 0.80× |

<details><summary>Per-seed median runtimes and peer factors</summary>

Each median below uses five completed runs for that seed. Ratios compare the same input and seed.

| Events | Workload | Seed | M A | M B-S | M B-H | Z A | Z B | M A / Z A | M B-S / Z B | M B-H / Z B |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10,000 | buildup | 42 | 5.6019 | 0.0214 | 0.0214 | 4.6192 | 0.0301 | 1.21× | 0.71× | 0.71× |
| 10,000 | buildup | 43 | 9.2228 | 0.0336 | 0.0348 | 7.4104 | 0.0499 | 1.24× | 0.67× | 0.70× |
| 10,000 | buildup | 44 | 8.9636 | 0.0403 | 0.0346 | — | 0.0575 | — | 0.70× | 0.60× |
| 10,000 | crowded | 42 | 5.7758 | 0.0171 | 0.0180 | 4.5011 | 0.0275 | 1.28× | 0.62× | 0.66× |
| 10,000 | crowded | 43 | 9.4663 | 0.0293 | 0.0310 | 7.4666 | 0.0452 | 1.27× | 0.65× | 0.69× |
| 10,000 | crowded | 44 | 10.5771 | 0.0295 | 0.0304 | 6.7141 | 0.0446 | 1.58× | 0.66× | 0.68× |
| 10,000 | mixed | 42 | 0.8475 | 0.0295 | 0.0360 | 0.7682 | 0.0289 | 1.10× | 1.02× | 1.25× |
| 10,000 | mixed | 43 | 1.5284 | 0.0385 | 0.0354 | 1.3000 | 0.0512 | 1.18× | 0.75× | 0.69× |
| 10,000 | mixed | 44 | 1.1643 | 0.0344 | 0.0346 | 0.9491 | 0.0488 | 1.23× | 0.71× | 0.71× |
| 10,000 | sweep | 42 | 6.5384 | 0.0213 | 0.0221 | 4.1102 | 0.0328 | 1.59× | 0.65× | 0.67× |
| 10,000 | sweep | 43 | 10.7156 | 0.0378 | 0.0367 | 7.3289 | 0.0599 | 1.46× | 0.63× | 0.61× |
| 10,000 | sweep | 44 | 9.6529 | 0.0368 | 0.0381 | 4.7603 | 0.0378 | 2.03× | 0.97× | 1.01× |
| 10,000 | cancel_churn | 42 | 0.0098 | 0.0124 | 0.0140 | 0.0176 | 0.0213 | 0.56× | 0.58× | 0.66× |
| 10,000 | cancel_churn | 43 | 0.0149 | 0.0219 | 0.0226 | 0.0294 | 0.0373 | 0.51× | 0.59× | 0.61× |
| 10,000 | cancel_churn | 44 | 0.0100 | 0.0126 | 0.0126 | 0.0166 | 0.0213 | 0.60× | 0.59× | 0.59× |
| 100,000 | buildup | 42 | — | 0.2146 | 0.2203 | — | 0.3847 | — | 0.56× | 0.57× |
| 100,000 | buildup | 43 | — | 0.3607 | 0.3592 | — | 0.6742 | — | 0.53× | 0.53× |
| 100,000 | buildup | 44 | — | 0.1930 | 0.2081 | — | 0.3159 | — | 0.61× | 0.66× |
| 100,000 | crowded | 42 | — | 0.1932 | 0.1906 | — | 0.3385 | — | 0.57× | 0.56× |
| 100,000 | crowded | 43 | — | 0.3078 | 0.3283 | — | 0.5805 | — | 0.53× | 0.57× |
| 100,000 | crowded | 44 | — | 0.1789 | 0.1816 | — | 0.3102 | — | 0.58× | 0.59× |
| 100,000 | mixed | 42 | — | 0.1977 | 0.2053 | — | 0.3427 | — | 0.58× | 0.60× |
| 100,000 | mixed | 43 | — | 0.4825 | 0.5144 | — | 0.5476 | — | 0.88× | 0.94× |
| 100,000 | mixed | 44 | — | 0.1706 | 0.1763 | — | 0.3008 | — | 0.57× | 0.59× |
| 100,000 | sweep | 42 | — | 0.2308 | 0.2437 | — | 0.4405 | — | 0.52× | 0.55× |
| 100,000 | sweep | 43 | — | 0.3939 | 0.4270 | — | 0.7670 | — | 0.51× | 0.56× |
| 100,000 | sweep | 44 | — | 0.2137 | 0.2069 | — | 0.3756 | — | 0.57× | 0.55× |
| 100,000 | cancel_churn | 42 | 0.0942 | 0.1302 | 0.1370 | 0.1809 | 0.2263 | 0.52× | 0.58× | 0.61× |
| 100,000 | cancel_churn | 43 | 0.1542 | 0.2385 | 0.2326 | 0.3024 | 0.3950 | 0.51× | 0.60× | 0.59× |
| 100,000 | cancel_churn | 44 | 0.0818 | 0.1217 | 0.1266 | 0.1667 | 0.2116 | 0.49× | 0.58× | 0.60× |

</details>

<details><summary>Relative time for each repetition</summary>

Each cell lists repetitions 1–5 in order. Numerator and denominator are separate sequential runs with the same input and repetition number; the factor is not a simultaneous measurement. A dash means either run stopped or was not attempted.

| Events | Workload | Seed | Maurice A / Zeynep A | Maurice B-S / Zeynep B | Maurice B-H / Zeynep B |
|---:|---|---:|---|---|---|
| 10,000 | buildup | 42 | 1.07×; 1.23×; 1.23×; 1.16×; 1.25× | 0.63×; 0.63×; 0.67×; 0.66×; 0.96× | 0.62×; 0.81×; 0.62×; 0.68×; 0.76× |
| 10,000 | buildup | 43 | 1.24×; 1.25×; 1.28×; 1.25×; 1.25× | 0.67×; 0.68×; 0.64×; 0.81×; 0.70× | 0.72×; 0.70×; 0.66×; 0.70×; 0.66× |
| 10,000 | buildup | 44 | 1.21×; 1.21×; 1.26×; —; — | 0.50×; 0.50×; 0.75×; 1.04×; 1.38× | 0.46×; 0.56×; 0.61×; 0.89×; 1.07× |
| 10,000 | crowded | 42 | 1.44×; 1.26×; 1.28×; 1.27×; 1.35× | 0.81×; 0.67×; 0.45×; 0.74×; 0.56× | 0.96×; 0.66×; 0.48×; 0.63×; 0.66× |
| 10,000 | crowded | 43 | 1.23×; 1.88×; 1.21×; 1.28×; 1.33× | 0.69×; 0.66×; 0.65×; 0.62×; 0.64× | 0.68×; 0.71×; 0.63×; 0.76×; 0.70× |
| 10,000 | crowded | 44 | 1.22×; 1.70×; 1.58×; 1.58×; 1.29× | 0.66×; 0.66×; 0.69×; 0.64×; 0.69× | 0.70×; 0.72×; 0.69×; 0.66×; 0.65× |
| 10,000 | mixed | 42 | 1.08×; 1.07×; 1.03×; 1.12×; 1.19× | 0.63×; 0.57×; 1.30×; 1.15×; 1.02× | 0.62×; 1.05×; 1.17×; 1.45×; 1.25× |
| 10,000 | mixed | 43 | 1.20×; 1.37×; 1.11×; 1.18×; 1.11× | 0.66×; 0.65×; 0.68×; 0.78×; 0.91× | 0.56×; 0.69×; 0.71×; 0.72×; 0.72× |
| 10,000 | mixed | 44 | 1.36×; 1.20×; 1.16×; 1.29×; 1.22× | 0.70×; 0.73×; 0.69×; 0.71×; 0.68× | 0.71×; 0.84×; 0.70×; 0.71×; 0.68× |
| 10,000 | sweep | 42 | 1.39×; 1.64×; 1.62×; 1.53×; 1.51× | 0.61×; 0.54×; 0.73×; 0.66×; 0.66× | 0.62×; 0.52×; 0.63×; 0.72×; 0.77× |
| 10,000 | sweep | 43 | 1.46×; 1.50×; 1.48×; 1.45×; 1.46× | 0.60×; 0.60×; 0.69×; 0.63×; 0.60× | 0.58×; 0.65×; 0.86×; 0.63×; 0.58× |
| 10,000 | sweep | 44 | 1.93×; 2.12×; 2.33×; 1.78×; 1.47× | 0.90×; 0.92×; 1.07×; 1.18×; 0.96× | 0.94×; 0.92×; 1.06×; 1.17×; 1.03× |
| 10,000 | cancel_churn | 42 | 0.54×; 0.54×; 0.50×; 0.53×; 0.57× | 0.74×; 0.49×; 0.60×; 0.52×; 0.62× | 0.69×; 0.56×; 0.86×; 0.52×; 0.70× |
| 10,000 | cancel_churn | 43 | 0.51×; 0.52×; 0.49×; 0.48×; 0.53× | 0.63×; 0.54×; 0.57×; 0.59×; 0.59× | 0.59×; 0.58×; 0.59×; 0.65×; 0.62× |
| 10,000 | cancel_churn | 44 | 0.60×; 0.46×; 0.53×; 0.60×; 0.59× | 0.61×; 0.58×; 0.57×; 0.64×; 0.65× | 0.61×; 0.59×; 0.59×; 0.62×; 0.57× |
| 100,000 | buildup | 42 | —; —; —; —; — | 0.65×; 0.58×; 0.52×; 0.48×; 0.53× | 0.63×; 0.56×; 0.55×; 0.54×; 0.73× |
| 100,000 | buildup | 43 | —; —; —; —; — | 0.52×; 0.53×; 0.55×; 0.52×; 0.54× | 0.52×; 0.55×; 0.33×; 0.54×; 0.54× |
| 100,000 | buildup | 44 | —; —; —; —; — | 0.61×; 0.59×; 0.51×; 0.64×; 0.61× | 0.93×; 0.69×; 0.46×; 0.67×; 0.71× |
| 100,000 | crowded | 42 | —; —; —; —; — | 0.58×; 0.57×; 0.52×; 0.55×; 0.61× | 0.56×; 0.58×; 0.60×; 0.54×; 0.55× |
| 100,000 | crowded | 43 | —; —; —; —; — | 0.52×; 0.53×; 0.57×; 0.50×; 0.52× | 0.55×; 0.57×; 0.56×; 0.51×; 0.62× |
| 100,000 | crowded | 44 | —; —; —; —; — | 0.59×; 0.50×; 0.58×; 0.57×; 0.64× | 0.61×; 0.55×; 0.56×; 0.53×; 0.61× |
| 100,000 | mixed | 42 | —; —; —; —; — | 0.52×; 0.52×; 0.57×; 0.60×; 0.57× | 0.61×; 0.53×; 0.59×; 0.59×; 0.61× |
| 100,000 | mixed | 43 | —; —; —; —; — | 0.94×; 0.91×; 0.98×; 0.85×; 0.85× | 0.94×; 0.95×; 1.07×; 0.95×; 0.89× |
| 100,000 | mixed | 44 | —; —; —; —; — | 0.65×; 0.43×; 0.64×; 0.57×; 0.53× | 0.63×; 0.46×; 0.55×; 0.69×; 0.55× |
| 100,000 | sweep | 42 | —; —; —; —; — | 0.51×; 0.52×; 0.53×; 0.54×; 0.54× | 0.54×; 0.58×; 0.61×; 0.56×; 0.53× |
| 100,000 | sweep | 43 | —; —; —; —; — | 0.52×; 0.51×; 0.51×; 0.50×; 0.51× | 0.55×; 0.56×; 0.56×; 0.53×; 0.57× |
| 100,000 | sweep | 44 | —; —; —; —; — | 0.56×; 0.59×; 0.53×; 0.56×; 0.64× | 0.55×; 0.60×; 0.50×; 0.55×; 0.73× |
| 100,000 | cancel_churn | 42 | 0.52×; 0.50×; 0.57×; 0.52×; 0.48× | 0.51×; 0.61×; 0.56×; 0.49×; 0.60× | 0.52×; 0.65×; 0.56×; 0.55×; 0.57× |
| 100,000 | cancel_churn | 43 | 0.53×; 0.50×; 0.52×; 0.52×; 0.48× | 0.65×; 0.60×; 0.52×; 0.55×; 0.56× | 0.60×; 0.55×; 0.67×; 0.54×; 0.61× |
| 100,000 | cancel_churn | 44 | 0.49×; 0.51×; 0.47×; 0.57×; 0.51× | 0.53×; 0.56×; 0.58×; 0.62×; 0.61× | 0.59×; 0.55×; 0.66×; 0.58×; 0.64× |

</details>

## Other assignment measures

Throughput is events divided by median replay time. Parsing is measured separately; estimated total is the sum of parsing and replay medians, **not a directly timed application run**. Latency is measured per event in separate runs, with nearest-rank p95/p99, and excludes network and queueing. Traced Python memory is measured separately after preloading input; it includes book state, the current result/fills and instrumentation, but is not process RSS.

<details><summary>Throughput, parsing, latency and memory by workload and version</summary>

The figures are medians across the three seed-specific measurements; latency and memory use one instrumented run per seed. First/last refer to 1,000-event latency medians. Memory lists peak/end MiB, with the final returned result retained. A dash means complete data were unavailable.

| Events | Workload | Version | Events/s | Parse / estimated total (s) | Latency p50 / p95 / p99 (µs) | First / last 1k (µs) | Traced peak / end (MiB) |
|---:|---|---|---:|---:|---:|---:|---:|
| 10,000 | buildup | maurice_A | 1,116 | 0.0175 / 8.9816 | 449.05 / 977.90 / 1,361.10 | 41.90 / 867.95 | 2.110 / 1.954 |
| 10,000 | buildup | maurice_B_sorted | 297,567 | 0.0175 / 0.0510 | 1.50 / 2.20 / 3.70 | 1.60 / 1.70 | 2.611 / 2.611 |
| 10,000 | buildup | maurice_B_heap | 288,872 | 0.0175 / 0.0523 | 1.60 / 2.90 / 5.40 | 2.20 / 1.60 | 2.611 / 2.611 |
| 10,000 | buildup | zeynep_A | — | 0.0175 / — | 379.55 / 780.40 / 1,144.90 | 39.00 / 730.10 | 1.033 / 0.877 |
| 10,000 | buildup | zeynep_B | 200,443 | 0.0175 / 0.0673 | 2.60 / 3.70 / 5.30 | 2.70 / 2.60 | 2.322 / 2.322 |
| 10,000 | crowded | maurice_A | 1,056 | 0.0173 / 9.4834 | 479.90 / 1,043.50 / 1,459.00 | 41.90 / 919.35 | 1.839 / 1.838 |
| 10,000 | crowded | maurice_B_sorted | 341,182 | 0.0173 / 0.0464 | 1.20 / 1.70 / 2.30 | 1.20 / 1.40 | 0.971 / 0.971 |
| 10,000 | crowded | maurice_B_heap | 329,137 | 0.0173 / 0.0477 | 1.30 / 1.70 / 1.90 | 1.25 / 1.30 | 0.971 / 0.971 |
| 10,000 | crowded | zeynep_A | 1,489 | 0.0173 / 6.7315 | 374.40 / 779.00 / 1,146.40 | 34.60 / 744.65 | 0.850 / 0.768 |
| 10,000 | crowded | zeynep_B | 224,071 | 0.0173 / 0.0619 | 2.30 / 3.60 / 5.20 | 2.40 / 2.50 | 1.516 / 1.516 |
| 10,000 | mixed | maurice_A | 8,589 | 0.0157 / 1.1800 | 53.20 / 215.20 / 379.60 | 5.50 / 92.90 | 0.371 / 0.334 |
| 10,000 | mixed | maurice_B_sorted | 290,454 | 0.0157 / 0.0501 | 1.60 / 3.20 / 5.50 | 1.50 / 1.60 | 0.870 / 0.845 |
| 10,000 | mixed | maurice_B_heap | 282,829 | 0.0157 / 0.0511 | 1.70 / 4.30 / 7.90 | 2.10 / 1.60 | 0.851 / 0.826 |
| 10,000 | mixed | zeynep_A | 10,536 | 0.0157 / 0.9648 | 45.50 / 145.00 / 355.90 | 5.90 / 90.80 | 0.248 / 0.209 |
| 10,000 | mixed | zeynep_B | 205,101 | 0.0157 / 0.0644 | 2.90 / 5.90 / 9.40 | 3.00 / 2.80 | 0.659 / 0.631 |
| 10,000 | sweep | maurice_A | 1,036 | 0.0158 / 9.6690 | 377.25 / 1,909.00 / 3,671.60 | 42.55 / 240.20 | 1.740 / 0.892 |
| 10,000 | sweep | maurice_B_sorted | 271,810 | 0.0158 / 0.0529 | 1.50 / 4.80 / 7.50 | 1.70 / 0.90 | 2.456 / 1.380 |
| 10,000 | sweep | maurice_B_heap | 272,496 | 0.0158 / 0.0525 | 1.40 / 5.00 / 7.80 | 1.60 / 0.80 | 2.456 / 1.350 |
| 10,000 | sweep | zeynep_A | 2,101 | 0.0158 / 4.7765 | 314.00 / 954.80 / 1,454.20 | 35.95 / 272.15 | 1.073 / 0.430 |
| 10,000 | sweep | zeynep_B | 264,849 | 0.0158 / 0.0539 | 2.60 / 9.70 / 15.30 | 3.00 / 1.30 | 2.060 / 1.223 |
| 10,000 | cancel_churn | maurice_A | 1,001,853 | 0.0144 / 0.0248 | 0.80 / 1.10 / 1.20 | 0.80 / 0.90 | 0.002 / 0.001 |
| 10,000 | cancel_churn | maurice_B_sorted | 793,166 | 0.0144 / 0.0275 | 1.30 / 1.70 / 2.00 | 1.20 / 1.30 | 0.002 / 0.001 |
| 10,000 | cancel_churn | maurice_B_heap | 713,119 | 0.0144 / 0.0291 | 1.30 / 1.70 / 1.90 | 1.20 / 1.30 | 0.002 / 0.001 |
| 10,000 | cancel_churn | zeynep_A | 569,541 | 0.0144 / 0.0326 | 1.85 / 2.40 / 4.20 | 1.80 / 1.80 | 0.002 / 0.001 |
| 10,000 | cancel_churn | zeynep_B | 469,217 | 0.0144 / 0.0363 | 2.20 / 2.80 / 3.50 | 2.20 / 2.30 | 0.011 / 0.010 |
| 100,000 | buildup | maurice_A | — | 0.1950 / — | — / — / — | — / — | — / — |
| 100,000 | buildup | maurice_B_sorted | 466,040 | 0.1950 / 0.4076 | 1.70 / 3.20 / 5.30 | 1.80 / 1.70 | 14.232 / 13.307 |
| 100,000 | buildup | maurice_B_heap | 453,842 | 0.1950 / 0.4197 | 1.70 / 2.90 / 4.70 | 1.70 / 1.90 | 14.233 / 13.308 |
| 100,000 | buildup | zeynep_A | — | 0.1950 / — | — / — / — | — / — | — / — |
| 100,000 | buildup | zeynep_B | 259,975 | 0.1950 / 0.5776 | 3.10 / 6.80 / 13.80 | 2.90 / 3.30 | 18.772 / 18.772 |
| 100,000 | crowded | maurice_A | — | 0.2058 / — | — / — / — | — / — | — / — |
| 100,000 | crowded | maurice_B_sorted | 517,469 | 0.2058 / 0.3991 | 1.40 / 2.30 / 3.80 | 2.30 / 1.40 | 12.214 / 11.350 |
| 100,000 | crowded | maurice_B_heap | 524,524 | 0.2058 / 0.3965 | 1.50 / 2.40 / 3.40 | 1.60 / 1.60 | 12.215 / 11.351 |
| 100,000 | crowded | zeynep_A | — | 0.2058 / — | — / — / — | — / — | — / — |
| 100,000 | crowded | zeynep_B | 295,450 | 0.2058 / 0.5443 | 2.60 / 3.90 / 6.90 | 2.10 / 2.60 | 18.772 / 18.772 |
| 100,000 | mixed | maurice_A | — | 0.2016 / — | — / — / — | — / — | — / — |
| 100,000 | mixed | maurice_B_sorted | 505,825 | 0.2016 / 0.3916 | 1.70 / 3.80 / 6.70 | 1.80 / 1.90 | 3.391 / 3.158 |
| 100,000 | mixed | maurice_B_heap | 487,103 | 0.2016 / 0.3992 | 1.90 / 4.90 / 8.90 | 1.80 / 1.90 | 3.368 / 3.135 |
| 100,000 | mixed | zeynep_A | — | 0.2016 / — | — / — / — | — / — | — / — |
| 100,000 | mixed | zeynep_B | 291,815 | 0.2016 / 0.5366 | 3.10 / 6.90 / 11.40 | 2.80 / 3.00 | 3.737 / 3.584 |
| 100,000 | sweep | maurice_A | — | 0.1864 / — | — / — / — | — / — | — / — |
| 100,000 | sweep | maurice_B_sorted | 433,310 | 0.1864 / 0.4311 | 1.80 / 6.40 / 10.10 | 3.25 / 1.10 | 9.985 / 5.978 |
| 100,000 | sweep | maurice_B_heap | 410,366 | 0.1864 / 0.4440 | 1.80 / 6.60 / 11.00 | 1.60 / 1.00 | 9.985 / 5.948 |
| 100,000 | sweep | zeynep_A | — | 0.1864 / — | — / — / — | — / — | — / — |
| 100,000 | sweep | zeynep_B | 227,018 | 0.1864 / 0.6408 | 3.10 / 9.90 / 15.70 | 2.70 / 1.60 | 13.720 / 7.877 |
| 100,000 | cancel_churn | maurice_A | 1,061,878 | 0.1947 / 0.3147 | 0.90 / 1.30 / 2.30 | 0.85 / 0.90 | 0.019 / 0.019 |
| 100,000 | cancel_churn | maurice_B_sorted | 768,267 | 0.1947 / 0.3546 | 1.20 / 1.70 / 2.70 | 1.30 / 1.30 | 0.022 / 0.020 |
| 100,000 | cancel_churn | maurice_B_heap | 730,098 | 0.1947 / 0.3594 | 1.30 / 1.90 / 3.90 | 1.30 / 1.40 | 0.023 / 0.022 |
| 100,000 | cancel_churn | zeynep_A | 552,650 | 0.1947 / 0.3996 | 1.90 / 2.70 / 4.60 | 2.00 / 2.00 | 0.015 / 0.014 |
| 100,000 | cancel_churn | zeynep_B | 441,956 | 0.1947 / 0.4445 | 2.30 / 3.40 / 5.40 | 2.40 / 2.60 | 0.028 / 0.026 |

</details>

Price-level and active-order peaks were sampled every 1,000 events. The tracing itself includes sampling allocations; for list-based books, temporary sets used to count price levels may increase the measured peak. After cancellation churn, end allocations and active orders were recorded separately; unavailable or stopped measurements are not zero.

All completed cancellation-churn memory runs ended with zero active orders and zero occupied levels. The sampled active-order peak was 1. Across these runs, Maurice B-H retained 2–3 estimated stale heap entries and Zeynep B retained 15–60; these observations concern only the tested streams.

<details><summary>Controlled construction and full market sell</summary>

Single attempts: build a fresh passive BUY book over 1,000 prices, then sell 100% of its quantity. Event creation is outside timing; construction includes fresh-book creation and validation. Sell time includes matching, state changes and fills. These are not five-run medians.

| Orders | Version | Construction (s) | Full sell (s) | Sell status |
|---:|---|---:|---:|---|
| 10000 | maurice_A | 3.0270 | 7.1276 | completed |
| 10000 | maurice_B_sorted | 0.0140 | 0.0036 | completed |
| 10000 | maurice_B_heap | 0.0143 | 0.0042 | completed |
| 10000 | zeynep_A | 2.7427 | 0.0049 | completed |
| 10000 | zeynep_B | 0.0190 | 0.0086 | completed |
| 100000 | maurice_A | timeout | — | not_run |
| 100000 | maurice_B_sorted | 0.2316 | 0.0729 | completed |
| 100000 | maurice_B_heap | 0.1856 | 0.0542 | completed |
| 100000 | zeynep_A | timeout | — | not_run |
| 100000 | zeynep_B | 0.2266 | 0.1209 | completed |

Controlled-phase relative time, Maurice / Zeynep:

| Orders | Phase | A / A | B-S / B | B-H / B |
|---:|---|---:|---:|---:|
| 10,000 | build | 1.10× | 0.74× | 0.75× |
| 10,000 | sell | 1455.53× | 0.41× | 0.49× |
| 100,000 | build | — | 1.02× | 0.82× |
| 100,000 | sell | — | 0.60× | 0.45× |

</details>

## Correctness and interpretation

All five peer versions passed the worked example and matched the reference on ordered results and final books for the first 1,000 events of every workload and seed; sampled input dictionaries were unchanged. In separate completed latency replays, ordered result hashes and final-book hashes matched among the versions that completed each workload. Timed-out cases cannot establish full-stream equivalence. These checks cover valid synthetic inputs and do not prove all behavior.

Both A implementations repeatedly search active orders; Maurice scans for best orders, while Zeynep filters and sorts eligible makers. Their B implementations use ID and price-level indexes. Maurice offers sorted and heap price indexes; Zeynep uses heaps. Cleanup and indexing can add overhead when the active book remains small, as cancellation churn demonstrates.

For the controlled passive BUY book, both A versions scan existing orders for duplicate IDs and opposite-side makers. With unique IDs and no opposite-side orders, each scan examines N(N−1)/2 entries if all N insertions complete: 49,995,000 at N=10,000. This operation count is derived from the input and code, not instrumented.

In the controlled 10,000-order full sell, Maurice A took 7.1276 s and Zeynep A 0.0049 s (about 1,455.5× in this single attempt). Maurice repeatedly scans for the next best order; Zeynep orders makers once and then traverses them. This is a workload-specific observation, not a five-run median or a general speed guarantee.

## Method and limitations

Replays use the same pre-generated streams, a fresh book and 100-event warm-up per attempt. Parsing and final inspection are outside the timed replay; counting rejections and fills is inside. Limits are 30 seconds for 10k and 60 seconds for 100k, after input loading. A timed-out configuration is not retried automatically; instrumentation for a primary timeout is omitted. The wall limit includes final result handling, so stopped runs have no precise replay time or factor.

Measured on Intel(R) Core(TM) Ultra 9 285H, CPython 3.14.6 / Windows 11 with the peer source modules from course repository `cogeorg/AlgorithmsFinance` at `be92fd501991ebf8aca829cf92981a21e28e5281`. Workloads are synthetic. Five repetitions, three seeds, machine load, fixed run order and instrumentation overhead limit generalization. The original assignment also asks for profiling and operation counts; these were not newly measured in this peer review. Raw runs, per-repetition factors, fingerprints and detailed instrumentation were retained locally outside this one-file submission.

AI assisted with the replay harness and report; the reviewer remains responsible for interpreting the results.
