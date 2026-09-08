# Backtest 2026-09-08T19:32:34Z

methods: abc_sem_transfer_global, dwpc_sem_transfer_global, dwpc_transfer_global; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_sem_transfer_global@0m | 12 | 0.0032 | 0 | 0 | 2 | 884 |
| abc_sem_transfer_global@6m | 12 | 0.0032 | 0 | 0 | 2 | 939 |
| abc_sem_transfer_global@12m | 12 | 0.0033 | 0 | 1 | 2 | 722 |
| abc_sem_transfer_global@24m | 12 | 0.012 | 1 | 1 | 3 | 838 |
| abc_sem_transfer_global@36m | 12 | 0.0132 | 1 | 2 | 3 | 845 |
| dwpc_sem_transfer_global@0m | 12 | 0.0014 | 0 | 0 | 0 | 2234 |
| dwpc_sem_transfer_global@6m | 12 | 0.0152 | 0 | 2 | 2 | 551 |
| dwpc_sem_transfer_global@12m | 12 | 0.0016 | 0 | 0 | 0 | 600 |
| dwpc_sem_transfer_global@24m | 12 | 0.0021 | 0 | 0 | 1 | 603 |
| dwpc_sem_transfer_global@36m | 12 | 0.0022 | 0 | 0 | 2 | 2375 |
| dwpc_transfer_global@0m | 12 | 0.0014 | 0 | 0 | 0 | 741 |
| dwpc_transfer_global@6m | 12 | 0.0568 | 2 | 2 | 2 | 591 |
| dwpc_transfer_global@12m | 12 | 0.0016 | 0 | 0 | 0 | 703 |
| dwpc_transfer_global@24m | 12 | 0.0019 | 0 | 0 | 1 | 919 |
| dwpc_transfer_global@36m | 12 | 0.002 | 0 | 0 | 1 | 1860 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_sem_transfer_global@0m | 11 | 0.0035 | 0 | 0 | 2 | 641 |
| abc_sem_transfer_global@6m | 11 | 0.0035 | 0 | 0 | 2 | 699 |
| abc_sem_transfer_global@12m | 11 | 0.0036 | 0 | 1 | 2 | 690 |
| abc_sem_transfer_global@24m | 11 | 0.0131 | 1 | 1 | 3 | 537 |
| abc_sem_transfer_global@36m | 11 | 0.0144 | 1 | 2 | 3 | 509 |
| dwpc_sem_transfer_global@0m | 11 | 0.0015 | 0 | 0 | 0 | 497 |
| dwpc_sem_transfer_global@6m | 11 | 0.0166 | 0 | 2 | 2 | 422 |
| dwpc_sem_transfer_global@12m | 11 | 0.0017 | 0 | 0 | 0 | 597 |
| dwpc_sem_transfer_global@24m | 11 | 0.0023 | 0 | 0 | 1 | 470 |
| dwpc_sem_transfer_global@36m | 11 | 0.0024 | 0 | 0 | 2 | 528 |
| dwpc_transfer_global@0m | 11 | 0.0016 | 0 | 0 | 0 | 714 |
| dwpc_transfer_global@6m | 11 | 0.062 | 2 | 2 | 2 | 406 |
| dwpc_transfer_global@12m | 11 | 0.0017 | 0 | 0 | 0 | 440 |
| dwpc_transfer_global@24m | 11 | 0.0021 | 0 | 0 | 1 | 462 |
| dwpc_transfer_global@36m | 11 | 0.0022 | 0 | 0 | 1 | 373 |

## Lead time (largest offset with rank <= 50)

| tag | abc_sem_transfer_global | dwpc_sem_transfer_global | dwpc_transfer_global |
|---|---|---|---|
| microclots | - | - | - |
| viral_persistence | - | - | - |
| gpcr_autoantibodies | - | - | - |
| circulating_spike | - | 6 | 6 |
| gut_antigen_persistence | - | 6 | 6 |
| immune_profiling_cortisol_ebv | 36 | - | - |
| serotonin | 36 | - | - |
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
| microclots | abc_sem_transfer_global | 0 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 38905 | y | ranked | 884 | 14.9 |
| microclots | abc_sem_transfer_global | 6 | 2021-02-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 38525 | y | ranked | 1050 | 7.8 |
| microclots | abc_sem_transfer_global | 12 | 2020-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 38524 | y | ranked | 690 | 7.4 |
| microclots | abc_sem_transfer_global | 24 | 2019-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 40042 | y | ranked | 838 | 6.3 |
| microclots | abc_sem_transfer_global | 36 | 2018-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 38833 | y | ranked | 845 | 5.9 |
| microclots | dwpc_sem_transfer_global | 0 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 47664 | y | ranked | 2234 | 4.6 |
| microclots | dwpc_sem_transfer_global | 6 | 2021-02-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 45932 | y | ranked | 2096 | 9.0 |
| microclots | dwpc_sem_transfer_global | 12 | 2020-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 46985 | y | ranked | 1894 | 9.5 |
| microclots | dwpc_sem_transfer_global | 24 | 2019-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 45911 | y | ranked | 2902 | 9.0 |
| microclots | dwpc_sem_transfer_global | 36 | 2018-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 45428 | y | ranked | 2831 | 8.0 |
| microclots | dwpc_transfer_global | 0 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 66207 | y | ranked | 1740 | 3.7 |
| microclots | dwpc_transfer_global | 6 | 2021-02-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 63802 | y | ranked | 1526 | 3.6 |
| microclots | dwpc_transfer_global | 12 | 2020-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 65350 | y | ranked | 1505 | 3.5 |
| microclots | dwpc_transfer_global | 24 | 2019-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 63951 | y | ranked | 1938 | 3.7 |
| microclots | dwpc_transfer_global | 36 | 2018-08-23 | 2021-08-23 | 2021-08-23 | 2021-08-23 | 63835 | y | ranked | 1860 | 3.4 |
| viral_persistence | abc_sem_transfer_global | 0 | 2021-06-23 | 2021-06-23 | - | 2021-06-23 | 38105 | y | ranked | 568 | 6.9 |
| viral_persistence | abc_sem_transfer_global | 6 | 2020-12-23 | 2021-06-23 | - | 2021-06-23 | 39467 | y | ranked | 464 | 6.3 |
| viral_persistence | abc_sem_transfer_global | 12 | 2020-06-23 | 2021-06-23 | - | 2021-06-23 | 39827 | y | ranked | 446 | 6.5 |
| viral_persistence | abc_sem_transfer_global | 24 | 2019-06-23 | 2021-06-23 | - | 2021-06-23 | 39120 | y | ranked | 457 | 5.9 |
| viral_persistence | abc_sem_transfer_global | 36 | 2018-06-23 | 2021-06-23 | - | 2021-06-23 | 38308 | y | ranked | 502 | 6.1 |
| viral_persistence | dwpc_sem_transfer_global | 0 | 2021-06-23 | 2021-06-23 | - | 2021-06-23 | 46626 | y | ranked | 412 | 9.8 |
| viral_persistence | dwpc_sem_transfer_global | 6 | 2020-12-23 | 2021-06-23 | - | 2021-06-23 | 49090 | y | ranked | 376 | 9.7 |
| viral_persistence | dwpc_sem_transfer_global | 12 | 2020-06-23 | 2021-06-23 | - | 2021-06-23 | 46360 | y | ranked | 396 | 9.2 |
| viral_persistence | dwpc_sem_transfer_global | 24 | 2019-06-23 | 2021-06-23 | - | 2021-06-23 | 45584 | y | ranked | 451 | 10.2 |
| viral_persistence | dwpc_sem_transfer_global | 36 | 2018-06-23 | 2021-06-23 | - | 2021-06-23 | 44953 | y | ranked | 528 | 8.4 |
| viral_persistence | dwpc_transfer_global | 0 | 2021-06-23 | 2021-06-23 | - | 2021-06-23 | 64920 | y | ranked | 399 | 3.3 |
| viral_persistence | dwpc_transfer_global | 6 | 2020-12-23 | 2021-06-23 | - | 2021-06-23 | 67362 | y | ranked | 327 | 3.6 |
| viral_persistence | dwpc_transfer_global | 12 | 2020-06-23 | 2021-06-23 | - | 2021-06-23 | 64729 | y | ranked | 325 | 3.7 |
| viral_persistence | dwpc_transfer_global | 24 | 2019-06-23 | 2021-06-23 | - | 2021-06-23 | 63202 | y | ranked | 315 | 3.1 |
| viral_persistence | dwpc_transfer_global | 36 | 2018-06-23 | 2021-06-23 | - | 2021-06-23 | 62697 | y | ranked | 364 | 3.4 |
| gpcr_autoantibodies | abc_sem_transfer_global | 0 | 2023-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 40738 | y | ranked | 1585 | 9.4 |
| gpcr_autoantibodies | abc_sem_transfer_global | 6 | 2023-04-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 39692 | y | ranked | 1700 | 7.5 |
| gpcr_autoantibodies | abc_sem_transfer_global | 12 | 2022-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 40625 | y | ranked | 1700 | 7.6 |
| gpcr_autoantibodies | abc_sem_transfer_global | 24 | 2021-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 39830 | y | ranked | 1966 | 6.9 |
| gpcr_autoantibodies | abc_sem_transfer_global | 36 | 2020-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 40326 | y | ranked | 1802 | 6.9 |
| gpcr_autoantibodies | dwpc_sem_transfer_global | 0 | 2023-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 48624 | y | ranked | 2995 | 11.1 |
| gpcr_autoantibodies | dwpc_sem_transfer_global | 6 | 2023-04-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 47186 | y | ranked | 2843 | 10.6 |
| gpcr_autoantibodies | dwpc_sem_transfer_global | 12 | 2022-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 47778 | y | ranked | 3061 | 10.5 |
| gpcr_autoantibodies | dwpc_sem_transfer_global | 24 | 2021-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 47313 | y | ranked | 3353 | 11.2 |
| gpcr_autoantibodies | dwpc_sem_transfer_global | 36 | 2020-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 49025 | y | ranked | 3330 | 9.1 |
| gpcr_autoantibodies | dwpc_transfer_global | 0 | 2023-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 67802 | y | ranked | 2238 | 3.6 |
| gpcr_autoantibodies | dwpc_transfer_global | 6 | 2023-04-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 66270 | y | ranked | 2295 | 3.6 |
| gpcr_autoantibodies | dwpc_transfer_global | 12 | 2022-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 66576 | y | ranked | 2431 | 4.0 |
| gpcr_autoantibodies | dwpc_transfer_global | 24 | 2021-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 65575 | y | ranked | 2421 | 3.7 |
| gpcr_autoantibodies | dwpc_transfer_global | 36 | 2020-10-26 | 2023-10-26 | 2023-10-26 | 2021-04-16 | 67627 | y | ranked | 2670 | 4.4 |
| circulating_spike | abc_sem_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 37189 | y | absent | - | 6.6 |
| circulating_spike | abc_sem_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 39081 | y | ranked | 8598 | 6.3 |
| circulating_spike | abc_sem_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 38325 | y | absent | - | 5.4 |
| circulating_spike | abc_sem_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 38329 | y | absent | - | 6.0 |
| circulating_spike | abc_sem_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 37082 | y | absent | - | 5.6 |
| circulating_spike | dwpc_sem_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 46203 | y | absent | - | 9.1 |
| circulating_spike | dwpc_sem_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 48608 | y | ranked | 12 | 9.5 |
| circulating_spike | dwpc_sem_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 45142 | y | absent | - | 9.3 |
| circulating_spike | dwpc_sem_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 45066 | y | absent | - | 10.1 |
| circulating_spike | dwpc_sem_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 44143 | y | absent | - | 7.8 |
| circulating_spike | dwpc_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 64388 | y | absent | - | 3.2 |
| circulating_spike | dwpc_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 67059 | y | ranked | 3 | 3.6 |
| circulating_spike | dwpc_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 62577 | y | ranked | 1416 | 2.9 |
| circulating_spike | dwpc_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 62662 | y | absent | - | 3.1 |
| circulating_spike | dwpc_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-06-16 | 61877 | y | absent | - | 3.4 |
| gut_antigen_persistence | abc_sem_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 37189 | y | ranked | 490 | 6.8 |
| gut_antigen_persistence | abc_sem_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 39081 | y | ranked | 445 | 6.6 |
| gut_antigen_persistence | abc_sem_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 38325 | y | ranked | 460 | 6.6 |
| gut_antigen_persistence | abc_sem_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 38329 | y | ranked | 461 | 6.0 |
| gut_antigen_persistence | abc_sem_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 37082 | y | ranked | 509 | 5.3 |
| gut_antigen_persistence | dwpc_sem_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 46203 | y | ranked | 387 | 8.6 |
| gut_antigen_persistence | dwpc_sem_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 48608 | y | ranked | 12 | 9.1 |
| gut_antigen_persistence | dwpc_sem_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 45142 | y | ranked | 411 | 7.9 |
| gut_antigen_persistence | dwpc_sem_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 45066 | y | ranked | 470 | 10.1 |
| gut_antigen_persistence | dwpc_sem_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 44143 | y | ranked | 520 | 8.2 |
| gut_antigen_persistence | dwpc_transfer_global | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 64388 | y | ranked | 358 | 3.9 |
| gut_antigen_persistence | dwpc_transfer_global | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 67059 | y | ranked | 3 | 3.3 |
| gut_antigen_persistence | dwpc_transfer_global | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 62577 | y | ranked | 312 | 3.5 |
| gut_antigen_persistence | dwpc_transfer_global | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 62662 | y | ranked | 320 | 2.9 |
| gut_antigen_persistence | dwpc_transfer_global | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2022-05-01 | 61877 | y | ranked | 360 | 3.1 |
| immune_profiling_cortisol_ebv | abc_sem_transfer_global | 0 | 2022-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 40336 | y | ranked | 641 | 7.9 |
| immune_profiling_cortisol_ebv | abc_sem_transfer_global | 6 | 2022-03-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 38765 | y | ranked | 699 | 6.7 |
| immune_profiling_cortisol_ebv | abc_sem_transfer_global | 12 | 2021-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 39584 | y | ranked | 722 | 6.6 |
| immune_profiling_cortisol_ebv | abc_sem_transfer_global | 24 | 2020-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 38903 | y | ranked | 62 | 6.0 |
| immune_profiling_cortisol_ebv | abc_sem_transfer_global | 36 | 2019-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 39950 | y | ranked | 32 | 6.0 |
| immune_profiling_cortisol_ebv | dwpc_sem_transfer_global | 0 | 2022-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 47774 | y | ranked | 497 | 9.3 |
| immune_profiling_cortisol_ebv | dwpc_sem_transfer_global | 6 | 2022-03-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 46225 | y | ranked | 551 | 9.9 |
| immune_profiling_cortisol_ebv | dwpc_sem_transfer_global | 12 | 2021-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 48127 | y | ranked | 600 | 9.1 |
| immune_profiling_cortisol_ebv | dwpc_sem_transfer_global | 24 | 2020-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 48031 | y | ranked | 256 | 10.1 |
| immune_profiling_cortisol_ebv | dwpc_sem_transfer_global | 36 | 2019-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 45983 | y | ranked | 186 | 8.3 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 0 | 2022-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 66613 | y | ranked | 340 | 3.8 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 6 | 2022-03-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 64812 | y | ranked | 360 | 3.7 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 12 | 2021-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 66922 | y | ranked | 399 | 3.6 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 24 | 2020-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 66149 | y | ranked | 352 | 3.4 |
| immune_profiling_cortisol_ebv | dwpc_transfer_global | 36 | 2019-09-28 | 2022-09-29 | 2022-09-29 | 2022-08-10 | 64069 | y | ranked | 245 | 3.1 |
| serotonin | abc_sem_transfer_global | 0 | 2022-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 38245 | y | ranked | 53 | 7.3 |
| serotonin | abc_sem_transfer_global | 6 | 2021-07-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 38998 | y | ranked | 55 | 6.3 |
| serotonin | abc_sem_transfer_global | 12 | 2021-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 37632 | y | ranked | 48 | 6.2 |
| serotonin | abc_sem_transfer_global | 24 | 2020-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 39468 | y | ranked | 9 | 6.1 |
| serotonin | abc_sem_transfer_global | 36 | 2019-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 37966 | y | ranked | 9 | 5.8 |
| serotonin | dwpc_sem_transfer_global | 0 | 2022-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 45472 | y | ranked | 422 | 9.5 |
| serotonin | dwpc_sem_transfer_global | 6 | 2021-07-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 46900 | y | ranked | 417 | 9.4 |
| serotonin | dwpc_sem_transfer_global | 12 | 2021-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 45714 | y | ranked | 285 | 8.7 |
| serotonin | dwpc_sem_transfer_global | 24 | 2020-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 45596 | y | ranked | 106 | 10.3 |
| serotonin | dwpc_sem_transfer_global | 36 | 2019-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 44856 | y | ranked | 104 | 7.5 |
| serotonin | dwpc_transfer_global | 0 | 2022-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 63390 | y | ranked | 714 | 3.3 |
| serotonin | dwpc_transfer_global | 6 | 2021-07-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 65397 | y | ranked | 591 | 3.6 |
| serotonin | dwpc_transfer_global | 12 | 2021-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 63327 | y | ranked | 440 | 3.2 |
| serotonin | dwpc_transfer_global | 24 | 2020-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 63403 | y | ranked | 141 | 3.3 |
| serotonin | dwpc_transfer_global | 36 | 2019-01-21 | 2022-01-21 | 2022-01-21 | 2023-10-16 | 62498 | y | ranked | 131 | 3.1 |
| wasf3 | abc_sem_transfer_global | 0 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 43383 | y | ranked | 18812 | 9.0 |
| wasf3 | abc_sem_transfer_global | 6 | 2023-02-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 41969 | y | ranked | 38177 | 7.1 |
| wasf3 | abc_sem_transfer_global | 12 | 2022-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 42707 | y | ranked | 18453 | 6.7 |
| wasf3 | abc_sem_transfer_global | 24 | 2021-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 40210 | y | ranked | 24473 | 6.2 |
| wasf3 | abc_sem_transfer_global | 36 | 2020-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 39168 | y | ranked | 17881 | 6.6 |
| wasf3 | dwpc_sem_transfer_global | 0 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 50657 | y | ranked | 32477 | 10.4 |
| wasf3 | dwpc_sem_transfer_global | 6 | 2023-02-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 48619 | y | ranked | 42090 | 10.2 |
| wasf3 | dwpc_sem_transfer_global | 12 | 2022-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 49514 | y | ranked | 31866 | 10.0 |
| wasf3 | dwpc_sem_transfer_global | 24 | 2021-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 48340 | y | ranked | 32870 | 11.2 |
| wasf3 | dwpc_sem_transfer_global | 36 | 2020-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 48226 | y | ranked | 32412 | 8.8 |
| wasf3 | dwpc_transfer_global | 0 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 70304 | y | ranked | 52988 | 3.5 |
| wasf3 | dwpc_transfer_global | 6 | 2023-02-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 68555 | y | ranked | 63909 | 4.0 |
| wasf3 | dwpc_transfer_global | 12 | 2022-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 68830 | y | ranked | 52069 | 3.5 |
| wasf3 | dwpc_transfer_global | 24 | 2021-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 67207 | y | ranked | 52865 | 3.1 |
| wasf3 | dwpc_transfer_global | 36 | 2020-08-14 | 2023-08-14 | 2023-08-14 | 2023-08-14 | 66531 | y | ranked | 51926 | 3.0 |
| complement | abc_sem_transfer_global | 0 | 2023-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 39866 | y | ranked | 10237 | 7.3 |
| complement | abc_sem_transfer_global | 6 | 2023-01-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 38246 | y | ranked | 939 | 7.9 |
| complement | abc_sem_transfer_global | 12 | 2022-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 39479 | y | ranked | 1015 | 7.0 |
| complement | abc_sem_transfer_global | 24 | 2021-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 38399 | y | ranked | 1097 | 6.3 |
| complement | abc_sem_transfer_global | 36 | 2020-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 39723 | y | ranked | 1928 | 6.1 |
| complement | dwpc_sem_transfer_global | 0 | 2023-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 48146 | y | ranked | 5256 | 10.1 |
| complement | dwpc_sem_transfer_global | 6 | 2023-01-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 45833 | y | ranked | 563 | 9.7 |
| complement | dwpc_sem_transfer_global | 12 | 2022-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 46993 | y | ranked | 597 | 10.0 |
| complement | dwpc_sem_transfer_global | 24 | 2021-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 46868 | y | ranked | 603 | 9.6 |
| complement | dwpc_sem_transfer_global | 36 | 2020-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 46347 | y | ranked | 2375 | 10.8 |
| complement | dwpc_transfer_global | 0 | 2023-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 67488 | y | ranked | 741 | 3.6 |
| complement | dwpc_transfer_global | 6 | 2023-01-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 64496 | y | ranked | 798 | 3.8 |
| complement | dwpc_transfer_global | 12 | 2022-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 65601 | y | ranked | 703 | 3.5 |
| complement | dwpc_transfer_global | 24 | 2021-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 65369 | y | ranked | 919 | 3.6 |
| complement | dwpc_transfer_global | 36 | 2020-07-14 | 2023-07-14 | 2023-07-14 | 2024-01-19 | 64497 | y | ranked | 3022 | 3.3 |
| muscle_mitochondria_pem | abc_sem_transfer_global | 0 | 2024-01-04 | 2024-01-04 | - | 2024-01-04 | 39106 | y | ranked | 97 | 8.1 |
| muscle_mitochondria_pem | abc_sem_transfer_global | 6 | 2023-07-04 | 2024-01-04 | - | 2024-01-04 | 39910 | y | ranked | 99 | 8.7 |
| muscle_mitochondria_pem | abc_sem_transfer_global | 12 | 2023-01-04 | 2024-01-04 | - | 2024-01-04 | 38194 | y | ranked | 128 | 6.9 |
| muscle_mitochondria_pem | abc_sem_transfer_global | 24 | 2022-01-04 | 2024-01-04 | - | 2024-01-04 | 38094 | y | ranked | 130 | 6.6 |
| muscle_mitochondria_pem | abc_sem_transfer_global | 36 | 2021-01-04 | 2024-01-04 | - | 2024-01-04 | 37161 | y | ranked | 124 | 6.7 |
| muscle_mitochondria_pem | dwpc_sem_transfer_global | 0 | 2024-01-04 | 2024-01-04 | - | 2024-01-04 | 47254 | y | ranked | 282 | 4.1 |
| muscle_mitochondria_pem | dwpc_sem_transfer_global | 6 | 2023-07-04 | 2024-01-04 | - | 2024-01-04 | 48314 | y | ranked | 255 | 9.9 |
| muscle_mitochondria_pem | dwpc_sem_transfer_global | 12 | 2023-01-04 | 2024-01-04 | - | 2024-01-04 | 45723 | y | ranked | 256 | 9.2 |
| muscle_mitochondria_pem | dwpc_sem_transfer_global | 24 | 2022-01-04 | 2024-01-04 | - | 2024-01-04 | 45523 | y | ranked | 305 | 9.8 |
| muscle_mitochondria_pem | dwpc_sem_transfer_global | 36 | 2021-01-04 | 2024-01-04 | - | 2024-01-04 | 45655 | y | ranked | 246 | 11.8 |
| muscle_mitochondria_pem | dwpc_transfer_global | 0 | 2024-01-04 | 2024-01-04 | - | 2024-01-04 | 65973 | y | ranked | 448 | 3.7 |
| muscle_mitochondria_pem | dwpc_transfer_global | 6 | 2023-07-04 | 2024-01-04 | - | 2024-01-04 | 67723 | y | ranked | 406 | 3.9 |
| muscle_mitochondria_pem | dwpc_transfer_global | 12 | 2023-01-04 | 2024-01-04 | - | 2024-01-04 | 64368 | y | ranked | 437 | 3.5 |
| muscle_mitochondria_pem | dwpc_transfer_global | 24 | 2022-01-04 | 2024-01-04 | - | 2024-01-04 | 63475 | y | ranked | 462 | 4.5 |
| muscle_mitochondria_pem | dwpc_transfer_global | 36 | 2021-01-04 | 2024-01-04 | - | 2024-01-04 | 63133 | y | ranked | 310 | 3.5 |
| blood_brain_barrier | abc_sem_transfer_global | 0 | 2024-02-22 | 2024-02-22 | - | 2024-02-22 | 39287 | n | absent | - | 7.4 |
| blood_brain_barrier | abc_sem_transfer_global | 6 | 2023-08-22 | 2024-02-22 | - | 2024-02-22 | 40556 | n | absent | - | 9.6 |
| blood_brain_barrier | abc_sem_transfer_global | 12 | 2023-02-22 | 2024-02-22 | - | 2024-02-22 | 38755 | n | absent | - | 7.8 |
| blood_brain_barrier | abc_sem_transfer_global | 24 | 2022-02-22 | 2024-02-22 | - | 2024-02-22 | 38742 | n | absent | - | 8.2 |
| blood_brain_barrier | abc_sem_transfer_global | 36 | 2021-02-22 | 2024-02-22 | - | 2024-02-22 | 38522 | n | absent | - | 8.0 |
| blood_brain_barrier | dwpc_sem_transfer_global | 0 | 2024-02-22 | 2024-02-22 | - | 2024-02-22 | 47284 | n | absent | - | 10.9 |
| blood_brain_barrier | dwpc_sem_transfer_global | 6 | 2023-08-22 | 2024-02-22 | - | 2024-02-22 | 48711 | n | absent | - | 11.1 |
| blood_brain_barrier | dwpc_sem_transfer_global | 12 | 2023-02-22 | 2024-02-22 | - | 2024-02-22 | 46453 | n | absent | - | 10.1 |
| blood_brain_barrier | dwpc_sem_transfer_global | 24 | 2022-02-22 | 2024-02-22 | - | 2024-02-22 | 45693 | n | absent | - | 9.5 |
| blood_brain_barrier | dwpc_sem_transfer_global | 36 | 2021-02-22 | 2024-02-22 | - | 2024-02-22 | 45928 | n | absent | - | 12.9 |
| blood_brain_barrier | dwpc_transfer_global | 0 | 2024-02-22 | 2024-02-22 | - | 2024-02-22 | 66204 | n | absent | - | 4.1 |
| blood_brain_barrier | dwpc_transfer_global | 6 | 2023-08-22 | 2024-02-22 | - | 2024-02-22 | 68041 | n | absent | - | 4.0 |
| blood_brain_barrier | dwpc_transfer_global | 12 | 2023-02-22 | 2024-02-22 | - | 2024-02-22 | 65147 | n | absent | - | 4.0 |
| blood_brain_barrier | dwpc_transfer_global | 24 | 2022-02-22 | 2024-02-22 | - | 2024-02-22 | 64061 | n | absent | - | 3.8 |
| blood_brain_barrier | dwpc_transfer_global | 36 | 2021-02-22 | 2024-02-22 | - | 2024-02-22 | 63800 | n | absent | - | 3.9 |
| tissue_t_cells | abc_sem_transfer_global | 0 | 2024-07-03 | 2024-07-03 | - | 2024-07-03 | 39889 | y | ranked | 460 | 9.8 |
| tissue_t_cells | abc_sem_transfer_global | 6 | 2024-01-03 | 2024-07-03 | - | 2024-07-03 | 39105 | y | ranked | 480 | 10.9 |
| tissue_t_cells | abc_sem_transfer_global | 12 | 2023-07-03 | 2024-07-03 | - | 2024-07-03 | 39903 | y | ranked | 497 | 10.1 |
| tissue_t_cells | abc_sem_transfer_global | 24 | 2022-07-03 | 2024-07-03 | - | 2024-07-03 | 39558 | y | ranked | 537 | 10.0 |
| tissue_t_cells | abc_sem_transfer_global | 36 | 2021-07-03 | 2024-07-03 | - | 2024-07-03 | 38199 | y | ranked | 504 | 9.4 |
| tissue_t_cells | dwpc_sem_transfer_global | 0 | 2024-07-03 | 2024-07-03 | - | 2024-07-03 | 48449 | y | ranked | 406 | 8.7 |
| tissue_t_cells | dwpc_sem_transfer_global | 6 | 2024-01-03 | 2024-07-03 | - | 2024-07-03 | 47251 | y | ranked | 422 | 13.0 |
| tissue_t_cells | dwpc_sem_transfer_global | 12 | 2023-07-03 | 2024-07-03 | - | 2024-07-03 | 48076 | y | ranked | 467 | 12.6 |
| tissue_t_cells | dwpc_sem_transfer_global | 24 | 2022-07-03 | 2024-07-03 | - | 2024-07-03 | 46288 | y | ranked | 464 | 12.3 |
| tissue_t_cells | dwpc_sem_transfer_global | 36 | 2021-07-03 | 2024-07-03 | - | 2024-07-03 | 46907 | y | ranked | 374 | 11.3 |
| tissue_t_cells | dwpc_transfer_global | 0 | 2024-07-03 | 2024-07-03 | - | 2024-07-03 | 67813 | y | ranked | 335 | 6.9 |
| tissue_t_cells | dwpc_transfer_global | 6 | 2024-01-03 | 2024-07-03 | - | 2024-07-03 | 65970 | y | ranked | 356 | 4.4 |
| tissue_t_cells | dwpc_transfer_global | 12 | 2023-07-03 | 2024-07-03 | - | 2024-07-03 | 67364 | y | ranked | 400 | 4.8 |
| tissue_t_cells | dwpc_transfer_global | 24 | 2022-07-03 | 2024-07-03 | - | 2024-07-03 | 64958 | y | ranked | 380 | 4.1 |
| tissue_t_cells | dwpc_transfer_global | 36 | 2021-07-03 | 2024-07-03 | - | 2024-07-03 | 65209 | y | ranked | 373 | 4.4 |
| ebv_ms (unscored) | abc_sem_transfer_global | 0 | 2022-01-21 | 2022-01-21 | - | 2022-01-21 | 33553 | y | ranked | 298 | 7.0 |
| ebv_ms (unscored) | abc_sem_transfer_global | 6 | 2021-07-21 | 2022-01-21 | - | 2022-01-21 | 33548 | y | ranked | 312 | 7.2 |
| ebv_ms (unscored) | abc_sem_transfer_global | 12 | 2021-01-21 | 2022-01-21 | - | 2022-01-21 | 32235 | y | ranked | 296 | 7.7 |
| ebv_ms (unscored) | abc_sem_transfer_global | 24 | 2020-01-21 | 2022-01-21 | - | 2022-01-21 | 31103 | y | ranked | 286 | 6.6 |
| ebv_ms (unscored) | abc_sem_transfer_global | 36 | 2019-01-21 | 2022-01-21 | - | 2022-01-21 | 31017 | y | ranked | 267 | 5.5 |
| ebv_ms (unscored) | dwpc_sem_transfer_global | 0 | 2022-01-21 | 2022-01-21 | - | 2022-01-21 | 39966 | y | ranked | 101 | 9.8 |
| ebv_ms (unscored) | dwpc_sem_transfer_global | 6 | 2021-07-21 | 2022-01-21 | - | 2022-01-21 | 39682 | y | ranked | 105 | 10.4 |
| ebv_ms (unscored) | dwpc_sem_transfer_global | 12 | 2021-01-21 | 2022-01-21 | - | 2022-01-21 | 38008 | y | ranked | 135 | 9.1 |
| ebv_ms (unscored) | dwpc_sem_transfer_global | 24 | 2020-01-21 | 2022-01-21 | - | 2022-01-21 | 37988 | y | ranked | 143 | 9.0 |
| ebv_ms (unscored) | dwpc_sem_transfer_global | 36 | 2019-01-21 | 2022-01-21 | - | 2022-01-21 | 37107 | y | ranked | 135 | 10.6 |
| ebv_ms (unscored) | dwpc_transfer_global | 0 | 2022-01-21 | 2022-01-21 | - | 2022-01-21 | 56248 | y | ranked | 72 | 4.1 |
| ebv_ms (unscored) | dwpc_transfer_global | 6 | 2021-07-21 | 2022-01-21 | - | 2022-01-21 | 55880 | y | ranked | 70 | 3.8 |
| ebv_ms (unscored) | dwpc_transfer_global | 12 | 2021-01-21 | 2022-01-21 | - | 2022-01-21 | 52795 | y | ranked | 76 | 3.5 |
| ebv_ms (unscored) | dwpc_transfer_global | 24 | 2020-01-21 | 2022-01-21 | - | 2022-01-21 | 52941 | y | ranked | 97 | 3.5 |
| ebv_ms (unscored) | dwpc_transfer_global | 36 | 2019-01-21 | 2022-01-21 | - | 2022-01-21 | 51517 | y | ranked | 89 | 3.3 |
| rituximab_mecfs (unscored) | abc_sem_transfer_global | 0 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 14128 | y | absent | - | 5.1 |
| rituximab_mecfs (unscored) | abc_sem_transfer_global | 6 | 2011-04-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 14011 | y | absent | - | 4.6 |
| rituximab_mecfs (unscored) | abc_sem_transfer_global | 12 | 2010-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 13786 | y | absent | - | 5.5 |
| rituximab_mecfs (unscored) | abc_sem_transfer_global | 24 | 2009-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 12830 | y | absent | - | 4.1 |
| rituximab_mecfs (unscored) | abc_sem_transfer_global | 36 | 2008-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 12517 | y | absent | - | 4.2 |
| rituximab_mecfs (unscored) | dwpc_sem_transfer_global | 0 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 16551 | y | absent | - | 6.7 |
| rituximab_mecfs (unscored) | dwpc_sem_transfer_global | 6 | 2011-04-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 15879 | y | absent | - | 6.9 |
| rituximab_mecfs (unscored) | dwpc_sem_transfer_global | 12 | 2010-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 15834 | y | absent | - | 5.9 |
| rituximab_mecfs (unscored) | dwpc_sem_transfer_global | 24 | 2009-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 15186 | y | absent | - | 5.8 |
| rituximab_mecfs (unscored) | dwpc_sem_transfer_global | 36 | 2008-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 14409 | y | absent | - | 3.5 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 0 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 23488 | y | absent | - | 3.4 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 6 | 2011-04-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 22517 | y | absent | - | 2.4 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 12 | 2010-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 22445 | y | absent | - | 2.4 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 24 | 2009-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 21701 | y | absent | - | 2.2 |
| rituximab_mecfs (unscored) | dwpc_transfer_global | 36 | 2008-10-19 | 2011-10-19 | 2011-10-19 | 2011-10-19 | 20591 | y | absent | - | 2.0 |
