# Backtest 2026-09-08T01:42:58Z

methods: popularity_transfer_global, abc_transfer_global, dwpc_transfer_global; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_global@0m | 12 | 0.0025 | 0 | 0 | 2 | 805 |
| abc_transfer_global@6m | 12 | 0.0025 | 0 | 0 | 2 | 879 |
| abc_transfer_global@12m | 12 | 0.0029 | 0 | 0 | 2 | 781 |
| abc_transfer_global@24m | 12 | 0.0084 | 0 | 1 | 3 | 750 |
| abc_transfer_global@36m | 12 | 0.009 | 0 | 2 | 3 | 717 |
| dwpc_transfer_global@0m | 12 | 0.0014 | 0 | 0 | 0 | 741 |
| dwpc_transfer_global@6m | 12 | 0.0568 | 2 | 2 | 2 | 591 |
| dwpc_transfer_global@12m | 12 | 0.0016 | 0 | 0 | 0 | 703 |
| dwpc_transfer_global@24m | 12 | 0.0019 | 0 | 0 | 1 | 919 |
| dwpc_transfer_global@36m | 12 | 0.002 | 0 | 0 | 1 | 1860 |
| popularity_transfer_global@0m | 12 | 0.0083 | 0 | 2 | 3 | 1000000000 |
| popularity_transfer_global@6m | 12 | 0.0216 | 0 | 3 | 6 | 382 |
| popularity_transfer_global@12m | 12 | 0.0117 | 0 | 2 | 5 | 202 |
| popularity_transfer_global@24m | 12 | 0.0255 | 1 | 2 | 4 | 1000000000 |
| popularity_transfer_global@36m | 12 | 0.0382 | 2 | 2 | 3 | 1000000000 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_global@0m | 11 | 0.0027 | 0 | 0 | 2 | 668 |
| abc_transfer_global@6m | 11 | 0.0028 | 0 | 0 | 2 | 738 |
| abc_transfer_global@12m | 11 | 0.0032 | 0 | 0 | 2 | 540 |
| abc_transfer_global@24m | 11 | 0.0091 | 0 | 1 | 3 | 530 |
| abc_transfer_global@36m | 11 | 0.0098 | 0 | 2 | 3 | 521 |
| dwpc_transfer_global@0m | 11 | 0.0016 | 0 | 0 | 0 | 714 |
| dwpc_transfer_global@6m | 11 | 0.062 | 2 | 2 | 2 | 406 |
| dwpc_transfer_global@12m | 11 | 0.0017 | 0 | 0 | 0 | 440 |
| dwpc_transfer_global@24m | 11 | 0.0021 | 0 | 0 | 1 | 462 |
| dwpc_transfer_global@36m | 11 | 0.0022 | 0 | 0 | 1 | 373 |
| popularity_transfer_global@0m | 11 | 0.009 | 0 | 2 | 3 | 1000000000 |
| popularity_transfer_global@6m | 11 | 0.0235 | 0 | 3 | 6 | 193 |
| popularity_transfer_global@12m | 11 | 0.0128 | 0 | 2 | 5 | 202 |
| popularity_transfer_global@24m | 11 | 0.0278 | 1 | 2 | 4 | 1000000000 |
| popularity_transfer_global@36m | 11 | 0.0417 | 2 | 2 | 3 | 1000000000 |

## Lead time (largest offset with rank <= 50)

| tag | popularity_transfer_global | abc_transfer_global | dwpc_transfer_global |
|---|---|---|---|
| microclots | 12 | - | - |
| viral_persistence | - | - | - |
| gpcr_autoantibodies | 0 | - | - |
| circulating_spike | 6 | - | 6 |
| gut_antigen_persistence | 6 | - | 6 |
| immune_profiling_cortisol_ebv | 36 | 36 | - |
| serotonin | 36 | 36 | - |
| wasf3 | - | - | - |
| complement | - | - | - |
| muscle_mitochondria_pem | - | - | - |
| blood_brain_barrier | - | - | - |
| tissue_t_cells | - | - | - |
| ebv_ms | - | - | - |
| rituximab_mecfs | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| microclots | popularity_transfer_global | 0 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 4805 | y | ranked | 289 | 0.6 |
| microclots | popularity_transfer_global | 6 | 2021-02-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 3940 | y | ranked | 382 | 0.6 |
| microclots | popularity_transfer_global | 12 | 2020-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 2899 | y | ranked | 49 | 0.6 |
| microclots | popularity_transfer_global | 24 | 2019-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 1962 | y | ranked | 358 | 0.6 |
| microclots | popularity_transfer_global | 36 | 2018-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 1889 | y | ranked | 488 | 0.6 |
| microclots | abc_transfer_global | 0 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 53043 | y | ranked | 805 | 2.8 |
| microclots | abc_transfer_global | 6 | 2021-02-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 53682 | y | ranked | 879 | 2.4 |
| microclots | abc_transfer_global | 12 | 2020-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 52741 | y | ranked | 540 | 2.4 |
| microclots | abc_transfer_global | 24 | 2019-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 55425 | y | ranked | 750 | 2.4 |
| microclots | abc_transfer_global | 36 | 2018-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 54013 | y | ranked | 717 | 2.3 |
| microclots | dwpc_transfer_global | 0 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 66207 | y | ranked | 1740 | 4.0 |
| microclots | dwpc_transfer_global | 6 | 2021-02-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 63802 | y | ranked | 1526 | 3.4 |
| microclots | dwpc_transfer_global | 12 | 2020-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 65350 | y | ranked | 1505 | 3.5 |
| microclots | dwpc_transfer_global | 24 | 2019-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 63951 | y | ranked | 1938 | 3.4 |
| microclots | dwpc_transfer_global | 36 | 2018-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 63835 | y | ranked | 1860 | 3.2 |
| viral_persistence | popularity_transfer_global | 0 | 2021-06-23 | 2021-06-23 | - | 2021-06-23 | 4490 | y | absent | - | 0.2 |
| viral_persistence | popularity_transfer_global | 6 | 2020-12-23 | 2021-06-23 | - | 2021-06-23 | 3582 | y | absent | - | 0.2 |
| viral_persistence | popularity_transfer_global | 12 | 2020-06-23 | 2021-06-23 | - | 2021-06-23 | 2538 | y | absent | - | 0.2 |
| viral_persistence | popularity_transfer_global | 24 | 2019-06-23 | 2021-06-23 | - | 2021-06-23 | 1944 | y | absent | - | 0.2 |
| viral_persistence | popularity_transfer_global | 36 | 2018-06-23 | 2021-06-23 | - | 2021-06-23 | 1870 | y | absent | - | 0.2 |
| viral_persistence | abc_transfer_global | 0 | 2021-06-23 | 2021-06-23 | - | 2021-06-23 | 52948 | y | ranked | 549 | 2.1 |
| viral_persistence | abc_transfer_global | 6 | 2020-12-23 | 2021-06-23 | - | 2021-06-23 | 54982 | y | ranked | 487 | 2.1 |
| viral_persistence | abc_transfer_global | 12 | 2020-06-23 | 2021-06-23 | - | 2021-06-23 | 54545 | y | ranked | 464 | 2.0 |
| viral_persistence | abc_transfer_global | 24 | 2019-06-23 | 2021-06-23 | - | 2021-06-23 | 53821 | y | ranked | 495 | 1.9 |
| viral_persistence | abc_transfer_global | 36 | 2018-06-23 | 2021-06-23 | - | 2021-06-23 | 52765 | y | ranked | 520 | 1.8 |
| viral_persistence | dwpc_transfer_global | 0 | 2021-06-23 | 2021-06-23 | - | 2021-06-23 | 64920 | y | ranked | 399 | 3.3 |
| viral_persistence | dwpc_transfer_global | 6 | 2020-12-23 | 2021-06-23 | - | 2021-06-23 | 67362 | y | ranked | 327 | 3.1 |
| viral_persistence | dwpc_transfer_global | 12 | 2020-06-23 | 2021-06-23 | - | 2021-06-23 | 64729 | y | ranked | 325 | 3.0 |
| viral_persistence | dwpc_transfer_global | 24 | 2019-06-23 | 2021-06-23 | - | 2021-06-23 | 63202 | y | ranked | 315 | 2.8 |
| viral_persistence | dwpc_transfer_global | 36 | 2018-06-23 | 2021-06-23 | - | 2021-06-23 | 62697 | y | ranked | 364 | 2.7 |
| gpcr_autoantibodies | popularity_transfer_global | 0 | 2023-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 7254 | y | ranked | 45 | 0.4 |
| gpcr_autoantibodies | popularity_transfer_global | 6 | 2023-04-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 6865 | y | ranked | 54 | 0.4 |
| gpcr_autoantibodies | popularity_transfer_global | 12 | 2022-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 6410 | y | ranked | 74 | 0.4 |
| gpcr_autoantibodies | popularity_transfer_global | 24 | 2021-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 5023 | y | ranked | 151 | 0.4 |
| gpcr_autoantibodies | popularity_transfer_global | 36 | 2020-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 3256 | y | ranked | 190 | 0.3 |
| gpcr_autoantibodies | abc_transfer_global | 0 | 2023-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 56832 | y | ranked | 1376 | 2.4 |
| gpcr_autoantibodies | abc_transfer_global | 6 | 2023-04-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 55611 | y | ranked | 1402 | 2.4 |
| gpcr_autoantibodies | abc_transfer_global | 12 | 2022-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 56224 | y | ranked | 1464 | 2.5 |
| gpcr_autoantibodies | abc_transfer_global | 24 | 2021-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 54954 | y | ranked | 1813 | 2.3 |
| gpcr_autoantibodies | abc_transfer_global | 36 | 2020-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 55581 | y | ranked | 1627 | 2.2 |
| gpcr_autoantibodies | dwpc_transfer_global | 0 | 2023-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 67802 | y | ranked | 2238 | 3.6 |
| gpcr_autoantibodies | dwpc_transfer_global | 6 | 2023-04-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 66270 | y | ranked | 2295 | 3.4 |
| gpcr_autoantibodies | dwpc_transfer_global | 12 | 2022-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 66576 | y | ranked | 2431 | 3.4 |
| gpcr_autoantibodies | dwpc_transfer_global | 24 | 2021-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 65575 | y | ranked | 2421 | 3.4 |
| gpcr_autoantibodies | dwpc_transfer_global | 36 | 2020-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 67627 | y | ranked | 2670 | 3.4 |
| circulating_spike | popularity_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 4115 | y | absent | - | 0.2 |
| circulating_spike | popularity_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 3118 | y | ranked | 12 | 0.1 |
| circulating_spike | popularity_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 2064 | y | ranked | 202 | 0.1 |
| circulating_spike | popularity_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 1929 | y | absent | - | 0.1 |
| circulating_spike | popularity_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 1840 | y | absent | - | 0.1 |
| circulating_spike | abc_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 50896 | y | absent | - | 2.0 |
| circulating_spike | abc_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 53334 | y | ranked | 4212 | 2.0 |
| circulating_spike | abc_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 51758 | y | ranked | 29729 | 1.8 |
| circulating_spike | abc_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 52224 | y | absent | - | 1.8 |
| circulating_spike | abc_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 50883 | y | absent | - | 1.8 |
| circulating_spike | dwpc_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 64388 | y | absent | - | 3.0 |
| circulating_spike | dwpc_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 67059 | y | ranked | 3 | 3.1 |
| circulating_spike | dwpc_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 62577 | y | ranked | 1416 | 2.9 |
| circulating_spike | dwpc_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 62662 | y | absent | - | 2.7 |
| circulating_spike | dwpc_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 61877 | y | absent | - | 2.7 |
| gut_antigen_persistence | popularity_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 4115 | y | absent | - | 0.2 |
| gut_antigen_persistence | popularity_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 3118 | y | ranked | 12 | 0.2 |
| gut_antigen_persistence | popularity_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 2064 | y | ranked | 202 | 0.2 |
| gut_antigen_persistence | popularity_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 1929 | y | absent | - | 0.2 |
| gut_antigen_persistence | popularity_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 1840 | y | absent | - | 0.2 |
| gut_antigen_persistence | abc_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 50896 | y | ranked | 488 | 2.0 |
| gut_antigen_persistence | abc_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 53334 | y | ranked | 477 | 2.0 |
| gut_antigen_persistence | abc_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 51758 | y | ranked | 484 | 1.8 |
| gut_antigen_persistence | abc_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 52224 | y | ranked | 497 | 2.0 |
| gut_antigen_persistence | abc_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 50883 | y | ranked | 521 | 1.8 |
| gut_antigen_persistence | dwpc_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 64388 | y | ranked | 358 | 3.2 |
| gut_antigen_persistence | dwpc_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 67059 | y | ranked | 3 | 3.1 |
| gut_antigen_persistence | dwpc_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 62577 | y | ranked | 312 | 2.9 |
| gut_antigen_persistence | dwpc_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 62662 | y | ranked | 320 | 2.8 |
| gut_antigen_persistence | dwpc_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 61877 | y | ranked | 360 | 2.7 |
| immune_profiling_cortisol_ebv | popularity_transfer_global | 0 | 2022-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 6315 | y | ranked | 177 | 0.3 |
| immune_profiling_cortisol_ebv | popularity_transfer_global | 6 | 2022-03-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 5623 | y | ranked | 193 | 0.3 |
| immune_profiling_cortisol_ebv | popularity_transfer_global | 12 | 2021-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 4940 | y | ranked | 188 | 0.3 |
| immune_profiling_cortisol_ebv | popularity_transfer_global | 24 | 2020-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 3098 | y | ranked | 11 | 0.2 |
| immune_profiling_cortisol_ebv | popularity_transfer_global | 36 | 2019-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 1966 | y | ranked | 4 | 0.2 |
| immune_profiling_cortisol_ebv | abc_transfer_global | 0 | 2022-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 55911 | y | ranked | 668 | 2.3 |
| immune_profiling_cortisol_ebv | abc_transfer_global | 6 | 2022-03-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 53838 | y | ranked | 738 | 2.2 |
| immune_profiling_cortisol_ebv | abc_transfer_global | 12 | 2021-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 54561 | y | ranked | 781 | 2.3 |
| immune_profiling_cortisol_ebv | abc_transfer_global | 24 | 2020-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 53176 | y | ranked | 70 | 2.0 |
| immune_profiling_cortisol_ebv | abc_transfer_global | 36 | 2019-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 55451 | y | ranked | 39 | 2.0 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 0 | 2022-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 66613 | y | ranked | 340 | 3.4 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 6 | 2022-03-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 64812 | y | ranked | 360 | 3.2 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 12 | 2021-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 66922 | y | ranked | 399 | 3.3 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 24 | 2020-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 66149 | y | ranked | 352 | 3.2 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 36 | 2019-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 64069 | y | ranked | 245 | 3.1 |
| serotonin | popularity_transfer_global | 0 | 2022-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 5378 | y | ranked | 15 | 0.2 |
| serotonin | popularity_transfer_global | 6 | 2021-07-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 4669 | y | ranked | 19 | 0.2 |
| serotonin | popularity_transfer_global | 12 | 2021-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 3718 | y | ranked | 12 | 0.1 |
| serotonin | popularity_transfer_global | 24 | 2020-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 1996 | y | ranked | 5 | 0.1 |
| serotonin | popularity_transfer_global | 36 | 2019-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 1914 | y | ranked | 5 | 0.1 |
| serotonin | abc_transfer_global | 0 | 2022-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 53030 | y | ranked | 81 | 2.0 |
| serotonin | abc_transfer_global | 6 | 2021-07-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 53841 | y | ranked | 82 | 2.1 |
| serotonin | abc_transfer_global | 12 | 2021-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 52443 | y | ranked | 57 | 1.9 |
| serotonin | abc_transfer_global | 24 | 2020-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 54239 | y | ranked | 14 | 1.9 |
| serotonin | abc_transfer_global | 36 | 2019-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 51896 | y | ranked | 15 | 1.8 |
| serotonin | dwpc_transfer_global | 0 | 2022-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 63390 | y | ranked | 714 | 3.1 |
| serotonin | dwpc_transfer_global | 6 | 2021-07-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 65397 | y | ranked | 591 | 3.1 |
| serotonin | dwpc_transfer_global | 12 | 2021-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 63327 | y | ranked | 440 | 3.1 |
| serotonin | dwpc_transfer_global | 24 | 2020-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 63403 | y | ranked | 141 | 2.8 |
| serotonin | dwpc_transfer_global | 36 | 2019-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 62498 | y | ranked | 131 | 2.8 |
| wasf3 | popularity_transfer_global | 0 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 1532 | y | absent | - | 0.1 |
| wasf3 | popularity_transfer_global | 6 | 2023-02-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 1423 | y | absent | - | 0.1 |
| wasf3 | popularity_transfer_global | 12 | 2022-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 1323 | y | absent | - | 0.1 |
| wasf3 | popularity_transfer_global | 24 | 2021-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 1165 | y | absent | - | 0.1 |
| wasf3 | popularity_transfer_global | 36 | 2020-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 1074 | y | absent | - | 0.1 |
| wasf3 | abc_transfer_global | 0 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 59969 | y | ranked | 26427 | 2.2 |
| wasf3 | abc_transfer_global | 6 | 2023-02-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 58069 | y | ranked | 53512 | 2.1 |
| wasf3 | abc_transfer_global | 12 | 2022-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 59026 | y | ranked | 25824 | 2.1 |
| wasf3 | abc_transfer_global | 24 | 2021-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 55323 | y | ranked | 34214 | 2.0 |
| wasf3 | abc_transfer_global | 36 | 2020-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 54055 | y | ranked | 24929 | 2.0 |
| wasf3 | dwpc_transfer_global | 0 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 70304 | y | ranked | 52988 | 3.2 |
| wasf3 | dwpc_transfer_global | 6 | 2023-02-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 68555 | y | ranked | 63909 | 3.1 |
| wasf3 | dwpc_transfer_global | 12 | 2022-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 68830 | y | ranked | 52069 | 3.2 |
| wasf3 | dwpc_transfer_global | 24 | 2021-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 67207 | y | ranked | 52865 | 3.0 |
| wasf3 | dwpc_transfer_global | 36 | 2020-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 66531 | y | ranked | 51926 | 3.0 |
| complement | popularity_transfer_global | 0 | 2023-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 7029 | y | ranked | 926 | 0.5 |
| complement | popularity_transfer_global | 6 | 2023-01-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 6641 | y | ranked | 76 | 0.4 |
| complement | popularity_transfer_global | 12 | 2022-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 6025 | y | ranked | 119 | 0.4 |
| complement | popularity_transfer_global | 24 | 2021-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 4649 | y | ranked | 181 | 0.5 |
| complement | popularity_transfer_global | 36 | 2020-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 2636 | y | ranked | 797 | 0.4 |
| complement | abc_transfer_global | 0 | 2023-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 55893 | y | ranked | 4705 | 2.4 |
| complement | abc_transfer_global | 6 | 2023-01-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 53337 | y | ranked | 1121 | 2.4 |
| complement | abc_transfer_global | 12 | 2022-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 54906 | y | ranked | 1182 | 2.4 |
| complement | abc_transfer_global | 24 | 2021-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 53459 | y | ranked | 1262 | 2.3 |
| complement | abc_transfer_global | 36 | 2020-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 54978 | y | ranked | 1949 | 2.2 |
| complement | dwpc_transfer_global | 0 | 2023-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 67488 | y | ranked | 741 | 3.5 |
| complement | dwpc_transfer_global | 6 | 2023-01-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 64496 | y | ranked | 798 | 3.3 |
| complement | dwpc_transfer_global | 12 | 2022-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 65601 | y | ranked | 703 | 3.4 |
| complement | dwpc_transfer_global | 24 | 2021-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 65369 | y | ranked | 919 | 3.4 |
| complement | dwpc_transfer_global | 36 | 2020-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 64497 | y | ranked | 3022 | 3.1 |
| muscle_mitochondria_pem | popularity_transfer_global | 0 | 2024-01-04 | 2024-01-04 | - | 2024-01-04 | 7353 | y | absent | - | 0.3 |
| muscle_mitochondria_pem | popularity_transfer_global | 6 | 2023-07-04 | 2024-01-04 | - | 2024-01-04 | 7023 | y | absent | - | 0.3 |
| muscle_mitochondria_pem | popularity_transfer_global | 12 | 2023-01-04 | 2024-01-04 | - | 2024-01-04 | 6633 | y | absent | - | 0.3 |
| muscle_mitochondria_pem | popularity_transfer_global | 24 | 2022-01-04 | 2024-01-04 | - | 2024-01-04 | 5324 | y | absent | - | 0.3 |
| muscle_mitochondria_pem | popularity_transfer_global | 36 | 2021-01-04 | 2024-01-04 | - | 2024-01-04 | 3619 | y | absent | - | 0.3 |
| muscle_mitochondria_pem | abc_transfer_global | 0 | 2024-01-04 | 2024-01-04 | - | 2024-01-04 | 54667 | y | ranked | 134 | 2.2 |
| muscle_mitochondria_pem | abc_transfer_global | 6 | 2023-07-04 | 2024-01-04 | - | 2024-01-04 | 55931 | y | ranked | 131 | 2.3 |
| muscle_mitochondria_pem | abc_transfer_global | 12 | 2023-01-04 | 2024-01-04 | - | 2024-01-04 | 53262 | y | ranked | 155 | 2.1 |
| muscle_mitochondria_pem | abc_transfer_global | 24 | 2022-01-04 | 2024-01-04 | - | 2024-01-04 | 52846 | y | ranked | 161 | 2.1 |
| muscle_mitochondria_pem | abc_transfer_global | 36 | 2021-01-04 | 2024-01-04 | - | 2024-01-04 | 51620 | y | ranked | 131 | 2.0 |
| muscle_mitochondria_pem | dwpc_transfer_global | 0 | 2024-01-04 | 2024-01-04 | - | 2024-01-04 | 65973 | y | ranked | 448 | 3.3 |
| muscle_mitochondria_pem | dwpc_transfer_global | 6 | 2023-07-04 | 2024-01-04 | - | 2024-01-04 | 67723 | y | ranked | 406 | 3.5 |
| muscle_mitochondria_pem | dwpc_transfer_global | 12 | 2023-01-04 | 2024-01-04 | - | 2024-01-04 | 64368 | y | ranked | 437 | 3.2 |
| muscle_mitochondria_pem | dwpc_transfer_global | 24 | 2022-01-04 | 2024-01-04 | - | 2024-01-04 | 63475 | y | ranked | 462 | 3.1 |
| muscle_mitochondria_pem | dwpc_transfer_global | 36 | 2021-01-04 | 2024-01-04 | - | 2024-01-04 | 63133 | y | ranked | 310 | 3.0 |
| blood_brain_barrier | popularity_transfer_global | 0 | 2024-02-22 | 2024-02-22 | - | 2024-02-22 | 7416 | n | absent | - | 0.2 |
| blood_brain_barrier | popularity_transfer_global | 6 | 2023-08-22 | 2024-02-22 | - | 2024-02-22 | 7138 | n | absent | - | 0.2 |
| blood_brain_barrier | popularity_transfer_global | 12 | 2023-02-22 | 2024-02-22 | - | 2024-02-22 | 6770 | n | absent | - | 0.2 |
| blood_brain_barrier | popularity_transfer_global | 24 | 2022-02-22 | 2024-02-22 | - | 2024-02-22 | 5499 | n | absent | - | 0.2 |
| blood_brain_barrier | popularity_transfer_global | 36 | 2021-02-22 | 2024-02-22 | - | 2024-02-22 | 3938 | n | absent | - | 0.2 |
| blood_brain_barrier | abc_transfer_global | 0 | 2024-02-22 | 2024-02-22 | - | 2024-02-22 | 54906 | n | absent | - | 2.2 |
| blood_brain_barrier | abc_transfer_global | 6 | 2023-08-22 | 2024-02-22 | - | 2024-02-22 | 56572 | n | absent | - | 2.2 |
| blood_brain_barrier | abc_transfer_global | 12 | 2023-02-22 | 2024-02-22 | - | 2024-02-22 | 54035 | n | absent | - | 2.1 |
| blood_brain_barrier | abc_transfer_global | 24 | 2022-02-22 | 2024-02-22 | - | 2024-02-22 | 53779 | n | absent | - | 2.1 |
| blood_brain_barrier | abc_transfer_global | 36 | 2021-02-22 | 2024-02-22 | - | 2024-02-22 | 53680 | n | absent | - | 2.0 |
| blood_brain_barrier | dwpc_transfer_global | 0 | 2024-02-22 | 2024-02-22 | - | 2024-02-22 | 66204 | n | absent | - | 3.2 |
| blood_brain_barrier | dwpc_transfer_global | 6 | 2023-08-22 | 2024-02-22 | - | 2024-02-22 | 68041 | n | absent | - | 3.3 |
| blood_brain_barrier | dwpc_transfer_global | 12 | 2023-02-22 | 2024-02-22 | - | 2024-02-22 | 65147 | n | absent | - | 3.1 |
| blood_brain_barrier | dwpc_transfer_global | 24 | 2022-02-22 | 2024-02-22 | - | 2024-02-22 | 64061 | n | absent | - | 3.0 |
| blood_brain_barrier | dwpc_transfer_global | 36 | 2021-02-22 | 2024-02-22 | - | 2024-02-22 | 63800 | n | absent | - | 2.9 |
| tissue_t_cells | popularity_transfer_global | 0 | 2024-07-03 | 2024-07-03 | - | 2024-07-03 | 7657 | y | absent | - | 0.3 |
| tissue_t_cells | popularity_transfer_global | 6 | 2024-01-03 | 2024-07-03 | - | 2024-07-03 | 7354 | y | absent | - | 0.3 |
| tissue_t_cells | popularity_transfer_global | 12 | 2023-07-03 | 2024-07-03 | - | 2024-07-03 | 7021 | y | absent | - | 0.2 |
| tissue_t_cells | popularity_transfer_global | 24 | 2022-07-03 | 2024-07-03 | - | 2024-07-03 | 5967 | y | absent | - | 0.2 |
| tissue_t_cells | popularity_transfer_global | 36 | 2021-07-03 | 2024-07-03 | - | 2024-07-03 | 4612 | y | absent | - | 0.2 |
| tissue_t_cells | abc_transfer_global | 0 | 2024-07-03 | 2024-07-03 | - | 2024-07-03 | 56020 | y | ranked | 433 | 2.3 |
| tissue_t_cells | abc_transfer_global | 6 | 2024-01-03 | 2024-07-03 | - | 2024-07-03 | 54666 | y | ranked | 448 | 2.2 |
| tissue_t_cells | abc_transfer_global | 12 | 2023-07-03 | 2024-07-03 | - | 2024-07-03 | 55920 | y | ranked | 492 | 2.2 |
| tissue_t_cells | abc_transfer_global | 24 | 2022-07-03 | 2024-07-03 | - | 2024-07-03 | 55109 | y | ranked | 530 | 2.1 |
| tissue_t_cells | abc_transfer_global | 36 | 2021-07-03 | 2024-07-03 | - | 2024-07-03 | 53263 | y | ranked | 518 | 2.0 |
| tissue_t_cells | dwpc_transfer_global | 0 | 2024-07-03 | 2024-07-03 | - | 2024-07-03 | 67813 | y | ranked | 335 | 3.3 |
| tissue_t_cells | dwpc_transfer_global | 6 | 2024-01-03 | 2024-07-03 | - | 2024-07-03 | 65970 | y | ranked | 356 | 3.1 |
| tissue_t_cells | dwpc_transfer_global | 12 | 2023-07-03 | 2024-07-03 | - | 2024-07-03 | 67364 | y | ranked | 400 | 3.6 |
| tissue_t_cells | dwpc_transfer_global | 24 | 2022-07-03 | 2024-07-03 | - | 2024-07-03 | 64958 | y | ranked | 380 | 3.2 |
| tissue_t_cells | dwpc_transfer_global | 36 | 2021-07-03 | 2024-07-03 | - | 2024-07-03 | 65209 | y | ranked | 373 | 3.1 |
| ebv_ms (unscored) | popularity_transfer_global | 0 | 2022-01-21 | 2022-01-21 | - | 2022-01-21 | 314 | y | absent | - | 0.2 |
| ebv_ms (unscored) | popularity_transfer_global | 6 | 2021-07-21 | 2022-01-21 | - | 2022-01-21 | 308 | y | absent | - | 0.2 |
| ebv_ms (unscored) | popularity_transfer_global | 12 | 2021-01-21 | 2022-01-21 | - | 2022-01-21 | 302 | y | absent | - | 0.2 |
| ebv_ms (unscored) | popularity_transfer_global | 24 | 2020-01-21 | 2022-01-21 | - | 2022-01-21 | 294 | y | absent | - | 0.2 |
| ebv_ms (unscored) | popularity_transfer_global | 36 | 2019-01-21 | 2022-01-21 | - | 2022-01-21 | 280 | y | absent | - | 0.2 |
| ebv_ms (unscored) | abc_transfer_global | 0 | 2022-01-21 | 2022-01-21 | - | 2022-01-21 | 46364 | y | ranked | 318 | 2.0 |
| ebv_ms (unscored) | abc_transfer_global | 6 | 2021-07-21 | 2022-01-21 | - | 2022-01-21 | 46081 | y | ranked | 325 | 1.8 |
| ebv_ms (unscored) | abc_transfer_global | 12 | 2021-01-21 | 2022-01-21 | - | 2022-01-21 | 44719 | y | ranked | 325 | 1.8 |
| ebv_ms (unscored) | abc_transfer_global | 24 | 2020-01-21 | 2022-01-21 | - | 2022-01-21 | 43195 | y | ranked | 334 | 1.7 |
| ebv_ms (unscored) | abc_transfer_global | 36 | 2019-01-21 | 2022-01-21 | - | 2022-01-21 | 42714 | y | ranked | 322 | 1.6 |
| ebv_ms (unscored) | dwpc_transfer_global | 0 | 2022-01-21 | 2022-01-21 | - | 2022-01-21 | 56248 | y | ranked | 72 | 2.9 |
| ebv_ms (unscored) | dwpc_transfer_global | 6 | 2021-07-21 | 2022-01-21 | - | 2022-01-21 | 55880 | y | ranked | 70 | 2.8 |
| ebv_ms (unscored) | dwpc_transfer_global | 12 | 2021-01-21 | 2022-01-21 | - | 2022-01-21 | 52795 | y | ranked | 76 | 2.6 |
| ebv_ms (unscored) | dwpc_transfer_global | 24 | 2020-01-21 | 2022-01-21 | - | 2022-01-21 | 52941 | y | ranked | 97 | 2.6 |
| ebv_ms (unscored) | dwpc_transfer_global | 36 | 2019-01-21 | 2022-01-21 | - | 2022-01-21 | 51517 | y | ranked | 89 | 2.5 |
| rituximab_mecfs (unscored) | popularity_transfer_global | 0 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 455 | y | absent | - | 0.1 |
| rituximab_mecfs (unscored) | popularity_transfer_global | 6 | 2011-04-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 448 | y | absent | - | 0.1 |
| rituximab_mecfs (unscored) | popularity_transfer_global | 12 | 2010-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 436 | y | absent | - | 0.1 |
| rituximab_mecfs (unscored) | popularity_transfer_global | 24 | 2009-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 418 | y | absent | - | 0.1 |
| rituximab_mecfs (unscored) | popularity_transfer_global | 36 | 2008-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 405 | y | absent | - | 0.1 |
| rituximab_mecfs (unscored) | abc_transfer_global | 0 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 20025 | y | absent | - | 1.3 |
| rituximab_mecfs (unscored) | abc_transfer_global | 6 | 2011-04-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 19960 | y | absent | - | 1.3 |
| rituximab_mecfs (unscored) | abc_transfer_global | 12 | 2010-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 19546 | y | absent | - | 1.3 |
| rituximab_mecfs (unscored) | abc_transfer_global | 24 | 2009-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 18324 | y | absent | - | 1.4 |
| rituximab_mecfs (unscored) | abc_transfer_global | 36 | 2008-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 18126 | y | absent | - | 1.2 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 0 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 23488 | y | absent | - | 2.0 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 6 | 2011-04-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 22517 | y | absent | - | 2.2 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 12 | 2010-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 22445 | y | absent | - | 2.0 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 24 | 2009-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 21701 | y | absent | - | 1.8 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 36 | 2008-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 20591 | y | absent | - | 1.7 |
