# Backtest 2026-09-08T01:36:36Z

methods: popularity_transfer_mesh, abc_transfer_mesh, dwpc_transfer_mesh; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_mesh@0m | 12 | 0.0068 | 0 | 1 | 3 | 1000000000 |
| abc_transfer_mesh@6m | 12 | 0.0105 | 0 | 2 | 6 | 306 |
| abc_transfer_mesh@12m | 12 | 0.0067 | 0 | 1 | 4 | 359 |
| abc_transfer_mesh@24m | 12 | 0.0062 | 0 | 1 | 4 | 475 |
| abc_transfer_mesh@36m | 12 | 0.0062 | 0 | 1 | 4 | 424 |
| dwpc_transfer_mesh@0m | 12 | 0.0022 | 0 | 0 | 2 | 1000000000 |
| dwpc_transfer_mesh@6m | 12 | 0.0032 | 0 | 0 | 2 | 798 |
| dwpc_transfer_mesh@12m | 12 | 0.002 | 0 | 0 | 1 | 927 |
| dwpc_transfer_mesh@24m | 12 | 0.0043 | 0 | 0 | 3 | 458 |
| dwpc_transfer_mesh@36m | 12 | 0.0046 | 0 | 0 | 3 | 441 |
| popularity_transfer_mesh@0m | 12 | 0.0105 | 1 | 1 | 2 | 1000000000 |
| popularity_transfer_mesh@6m | 12 | 0.0146 | 0 | 3 | 7 | 99 |
| popularity_transfer_mesh@12m | 12 | 0.0104 | 0 | 3 | 7 | 161 |
| popularity_transfer_mesh@24m | 12 | 0.0085 | 0 | 2 | 7 | 175 |
| popularity_transfer_mesh@36m | 12 | 0.0086 | 0 | 2 | 7 | 166 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_mesh@0m | 11 | 0.0074 | 0 | 1 | 3 | 2786 |
| abc_transfer_mesh@6m | 11 | 0.0114 | 0 | 2 | 6 | 177 |
| abc_transfer_mesh@12m | 11 | 0.0073 | 0 | 1 | 4 | 331 |
| abc_transfer_mesh@24m | 11 | 0.0067 | 0 | 1 | 4 | 307 |
| abc_transfer_mesh@36m | 11 | 0.0068 | 0 | 1 | 4 | 314 |
| dwpc_transfer_mesh@0m | 11 | 0.0024 | 0 | 0 | 2 | 3739 |
| dwpc_transfer_mesh@6m | 11 | 0.0035 | 0 | 0 | 2 | 602 |
| dwpc_transfer_mesh@12m | 11 | 0.0021 | 0 | 0 | 1 | 772 |
| dwpc_transfer_mesh@24m | 11 | 0.0046 | 0 | 0 | 3 | 458 |
| dwpc_transfer_mesh@36m | 11 | 0.005 | 0 | 0 | 3 | 377 |
| popularity_transfer_mesh@0m | 11 | 0.0114 | 1 | 1 | 2 | 3513 |
| popularity_transfer_mesh@6m | 11 | 0.0159 | 0 | 3 | 7 | 77 |
| popularity_transfer_mesh@12m | 11 | 0.0114 | 0 | 3 | 7 | 128 |
| popularity_transfer_mesh@24m | 11 | 0.0092 | 0 | 2 | 7 | 128 |
| popularity_transfer_mesh@36m | 11 | 0.0094 | 0 | 2 | 7 | 130 |

## Lead time (largest offset with rank <= 50)

| tag | popularity_transfer_mesh | abc_transfer_mesh | dwpc_transfer_mesh |
|---|---|---|---|
| microclots | - | - | - |
| viral_persistence | - | - | - |
| gpcr_autoantibodies | - | 36 | - |
| circulating_spike | 36 | - | - |
| gut_antigen_persistence | 36 | - | - |
| immune_profiling_cortisol_ebv | 12 | 6 | - |
| serotonin | - | - | - |
| wasf3 | - | - | - |
| complement | - | - | - |
| muscle_mitochondria_pem | - | - | - |
| blood_brain_barrier | - | - | - |
| tissue_t_cells | - | 6 | - |
| ebv_ms | - | - | - |
| rituximab_mecfs | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| microclots | popularity_transfer_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 12038 | y | ranked | 3513 | 0.9 |
| microclots | popularity_transfer_mesh | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 12174 | y | ranked | 5436 | 0.9 |
| microclots | popularity_transfer_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 11698 | y | ranked | 2863 | 0.8 |
| microclots | popularity_transfer_mesh | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 11264 | y | ranked | 3013 | 0.8 |
| microclots | popularity_transfer_mesh | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 10947 | y | ranked | 3652 | 0.8 |
| microclots | abc_transfer_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13800 | y | ranked | 2786 | 5.7 |
| microclots | abc_transfer_mesh | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14340 | y | ranked | 3909 | 7.1 |
| microclots | abc_transfer_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14424 | y | ranked | 3879 | 4.6 |
| microclots | abc_transfer_mesh | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14092 | y | ranked | 4002 | 3.7 |
| microclots | abc_transfer_mesh | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13749 | y | ranked | 4419 | 3.5 |
| microclots | dwpc_transfer_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13932 | y | ranked | 2636 | 6.5 |
| microclots | dwpc_transfer_mesh | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14452 | y | ranked | 2937 | 7.8 |
| microclots | dwpc_transfer_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14571 | y | ranked | 4545 | 5.4 |
| microclots | dwpc_transfer_mesh | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14248 | y | ranked | 3946 | 4.7 |
| microclots | dwpc_transfer_mesh | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13912 | y | ranked | 4837 | 4.3 |
| viral_persistence | popularity_transfer_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 12212 | y | absent | - | 0.7 |
| viral_persistence | popularity_transfer_mesh | 6 | 2020-06-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 11942 | y | ranked | 955 | 0.7 |
| viral_persistence | popularity_transfer_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 11475 | y | ranked | 1080 | 0.6 |
| viral_persistence | popularity_transfer_mesh | 24 | 2018-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 11152 | y | ranked | 1030 | 0.6 |
| viral_persistence | popularity_transfer_mesh | 36 | 2017-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 10833 | y | ranked | 966 | 0.6 |
| viral_persistence | abc_transfer_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14332 | y | absent | - | 7.5 |
| viral_persistence | abc_transfer_mesh | 6 | 2020-06-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14587 | y | ranked | 815 | 5.5 |
| viral_persistence | abc_transfer_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14302 | y | ranked | 1118 | 3.7 |
| viral_persistence | abc_transfer_mesh | 24 | 2018-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13997 | y | ranked | 1081 | 3.6 |
| viral_persistence | abc_transfer_mesh | 36 | 2017-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13647 | y | ranked | 1021 | 3.3 |
| viral_persistence | dwpc_transfer_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14421 | y | absent | - | 8.3 |
| viral_persistence | dwpc_transfer_mesh | 6 | 2020-06-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14703 | y | ranked | 1696 | 6.1 |
| viral_persistence | dwpc_transfer_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14445 | y | ranked | 927 | 4.2 |
| viral_persistence | dwpc_transfer_mesh | 24 | 2018-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14150 | y | ranked | 888 | 4.1 |
| viral_persistence | dwpc_transfer_mesh | 36 | 2017-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13810 | y | ranked | 862 | 4.0 |
| gpcr_autoantibodies | popularity_transfer_mesh | 0 | 2020-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 12164 | y | ranked | 830 | 0.7 |
| gpcr_autoantibodies | popularity_transfer_mesh | 6 | 2020-03-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 11646 | y | ranked | 77 | 0.7 |
| gpcr_autoantibodies | popularity_transfer_mesh | 12 | 2019-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 11387 | y | ranked | 74 | 0.7 |
| gpcr_autoantibodies | popularity_transfer_mesh | 24 | 2018-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 11076 | y | ranked | 72 | 0.6 |
| gpcr_autoantibodies | popularity_transfer_mesh | 36 | 2017-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 10747 | y | ranked | 79 | 0.6 |
| gpcr_autoantibodies | abc_transfer_mesh | 0 | 2020-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14426 | y | ranked | 1115 | 6.5 |
| gpcr_autoantibodies | abc_transfer_mesh | 6 | 2020-03-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14416 | y | ranked | 62 | 4.3 |
| gpcr_autoantibodies | abc_transfer_mesh | 12 | 2019-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14220 | y | ranked | 47 | 3.6 |
| gpcr_autoantibodies | abc_transfer_mesh | 24 | 2018-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 13902 | y | ranked | 49 | 3.6 |
| gpcr_autoantibodies | abc_transfer_mesh | 36 | 2017-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 13540 | y | ranked | 49 | 3.4 |
| gpcr_autoantibodies | dwpc_transfer_mesh | 0 | 2020-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14534 | y | ranked | 2848 | 7.3 |
| gpcr_autoantibodies | dwpc_transfer_mesh | 6 | 2020-03-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14570 | y | ranked | 602 | 4.9 |
| gpcr_autoantibodies | dwpc_transfer_mesh | 12 | 2019-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14366 | y | ranked | 266 | 4.2 |
| gpcr_autoantibodies | dwpc_transfer_mesh | 24 | 2018-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14059 | y | ranked | 251 | 4.0 |
| gpcr_autoantibodies | dwpc_transfer_mesh | 36 | 2017-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 13706 | y | ranked | 240 | 3.8 |
| circulating_spike | popularity_transfer_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 12164 | y | absent | - | 0.7 |
| circulating_spike | popularity_transfer_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 11646 | y | ranked | 49 | 0.6 |
| circulating_spike | popularity_transfer_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 11387 | y | ranked | 48 | 0.7 |
| circulating_spike | popularity_transfer_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 11076 | y | ranked | 49 | 0.6 |
| circulating_spike | popularity_transfer_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 10747 | y | ranked | 47 | 0.6 |
| circulating_spike | abc_transfer_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14403 | y | absent | - | 6.4 |
| circulating_spike | abc_transfer_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14401 | y | ranked | 436 | 4.3 |
| circulating_spike | abc_transfer_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14216 | y | ranked | 511 | 3.7 |
| circulating_spike | abc_transfer_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 13899 | y | ranked | 475 | 3.6 |
| circulating_spike | abc_transfer_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 13532 | y | ranked | 424 | 3.5 |
| circulating_spike | dwpc_transfer_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14511 | y | absent | - | 7.3 |
| circulating_spike | dwpc_transfer_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14555 | y | ranked | 384 | 4.9 |
| circulating_spike | dwpc_transfer_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14363 | y | ranked | 540 | 4.3 |
| circulating_spike | dwpc_transfer_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14054 | y | ranked | 458 | 4.1 |
| circulating_spike | dwpc_transfer_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 13698 | y | ranked | 377 | 3.8 |
| gut_antigen_persistence | popularity_transfer_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 12164 | y | absent | - | 0.7 |
| gut_antigen_persistence | popularity_transfer_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 11646 | y | ranked | 49 | 0.6 |
| gut_antigen_persistence | popularity_transfer_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 11387 | y | ranked | 48 | 0.7 |
| gut_antigen_persistence | popularity_transfer_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 11076 | y | ranked | 49 | 0.6 |
| gut_antigen_persistence | popularity_transfer_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 10747 | y | ranked | 47 | 0.6 |
| gut_antigen_persistence | abc_transfer_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14403 | y | absent | - | 6.5 |
| gut_antigen_persistence | abc_transfer_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14401 | y | ranked | 436 | 4.3 |
| gut_antigen_persistence | abc_transfer_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14216 | y | ranked | 511 | 3.6 |
| gut_antigen_persistence | abc_transfer_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 13899 | y | ranked | 475 | 3.5 |
| gut_antigen_persistence | abc_transfer_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 13532 | y | ranked | 424 | 3.3 |
| gut_antigen_persistence | dwpc_transfer_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14511 | y | absent | - | 7.4 |
| gut_antigen_persistence | dwpc_transfer_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14555 | y | ranked | 384 | 4.8 |
| gut_antigen_persistence | dwpc_transfer_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14363 | y | ranked | 540 | 4.2 |
| gut_antigen_persistence | dwpc_transfer_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14054 | y | ranked | 458 | 4.1 |
| gut_antigen_persistence | dwpc_transfer_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 13698 | y | ranked | 377 | 3.8 |
| immune_profiling_cortisol_ebv | popularity_transfer_mesh | 0 | 2021-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 11818 | y | ranked | 10 | 0.9 |
| immune_profiling_cortisol_ebv | popularity_transfer_mesh | 6 | 2021-01-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 12164 | y | ranked | 13 | 0.9 |
| immune_profiling_cortisol_ebv | popularity_transfer_mesh | 12 | 2020-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 12050 | y | ranked | 27 | 0.9 |
| immune_profiling_cortisol_ebv | popularity_transfer_mesh | 24 | 2019-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 11347 | y | ranked | 67 | 0.8 |
| immune_profiling_cortisol_ebv | popularity_transfer_mesh | 36 | 2018-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 11029 | y | ranked | 64 | 0.8 |
| immune_profiling_cortisol_ebv | abc_transfer_mesh | 0 | 2021-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13435 | y | ranked | 17 | 5.9 |
| immune_profiling_cortisol_ebv | abc_transfer_mesh | 6 | 2021-01-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14072 | y | ranked | 33 | 5.3 |
| immune_profiling_cortisol_ebv | abc_transfer_mesh | 12 | 2020-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14422 | y | ranked | 71 | 5.6 |
| immune_profiling_cortisol_ebv | abc_transfer_mesh | 24 | 2019-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14170 | y | ranked | 102 | 3.7 |
| immune_profiling_cortisol_ebv | abc_transfer_mesh | 36 | 2018-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13837 | y | ranked | 101 | 3.6 |
| immune_profiling_cortisol_ebv | dwpc_transfer_mesh | 0 | 2021-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13576 | y | ranked | 62 | 6.8 |
| immune_profiling_cortisol_ebv | dwpc_transfer_mesh | 6 | 2021-01-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14187 | y | ranked | 64 | 5.9 |
| immune_profiling_cortisol_ebv | dwpc_transfer_mesh | 12 | 2020-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14537 | y | ranked | 1872 | 6.4 |
| immune_profiling_cortisol_ebv | dwpc_transfer_mesh | 24 | 2019-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14315 | y | ranked | 104 | 4.5 |
| immune_profiling_cortisol_ebv | dwpc_transfer_mesh | 36 | 2018-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13990 | y | ranked | 95 | 4.1 |
| serotonin | popularity_transfer_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 11987 | y | ranked | 57 | 0.8 |
| serotonin | popularity_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 12192 | y | ranked | 99 | 0.7 |
| serotonin | popularity_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 11856 | y | ranked | 161 | 0.7 |
| serotonin | popularity_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 11292 | y | ranked | 175 | 0.6 |
| serotonin | popularity_transfer_mesh | 36 | 2018-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 10985 | y | ranked | 166 | 0.6 |
| serotonin | abc_transfer_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13688 | y | ranked | 123 | 5.5 |
| serotonin | abc_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14287 | y | ranked | 177 | 7.1 |
| serotonin | abc_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14452 | y | ranked | 331 | 4.6 |
| serotonin | abc_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14114 | y | ranked | 294 | 3.5 |
| serotonin | abc_transfer_mesh | 36 | 2018-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13789 | y | ranked | 270 | 3.4 |
| serotonin | dwpc_transfer_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13816 | y | ranked | 182 | 6.3 |
| serotonin | dwpc_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14394 | y | ranked | 3513 | 7.8 |
| serotonin | dwpc_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14588 | y | ranked | 1239 | 5.2 |
| serotonin | dwpc_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14262 | y | ranked | 70 | 4.0 |
| serotonin | dwpc_transfer_mesh | 36 | 2018-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13946 | y | ranked | 61 | 4.0 |
| wasf3 | popularity_transfer_mesh | 0 | 2023-08-14 | 2023-08-14 | - | 2023-08-14 | 6681 | n | absent | - | 0.4 |
| wasf3 | popularity_transfer_mesh | 6 | 2023-02-14 | 2023-08-14 | - | 2023-08-14 | 6602 | n | absent | - | 0.4 |
| wasf3 | popularity_transfer_mesh | 12 | 2022-08-14 | 2023-08-14 | - | 2023-08-14 | 6501 | n | absent | - | 0.4 |
| wasf3 | popularity_transfer_mesh | 24 | 2021-08-14 | 2023-08-14 | - | 2023-08-14 | 6256 | n | absent | - | 0.4 |
| wasf3 | popularity_transfer_mesh | 36 | 2020-08-14 | 2023-08-14 | - | 2023-08-14 | 5925 | n | absent | - | 0.3 |
| wasf3 | abc_transfer_mesh | 0 | 2023-08-14 | 2023-08-14 | - | 2023-08-14 | 10586 | n | absent | - | 6.3 |
| wasf3 | abc_transfer_mesh | 6 | 2023-02-14 | 2023-08-14 | - | 2023-08-14 | 10553 | n | absent | - | 5.7 |
| wasf3 | abc_transfer_mesh | 12 | 2022-08-14 | 2023-08-14 | - | 2023-08-14 | 10486 | n | absent | - | 5.4 |
| wasf3 | abc_transfer_mesh | 24 | 2021-08-14 | 2023-08-14 | - | 2023-08-14 | 10181 | n | absent | - | 4.7 |
| wasf3 | abc_transfer_mesh | 36 | 2020-08-14 | 2023-08-14 | - | 2023-08-14 | 9695 | n | absent | - | 5.2 |
| wasf3 | dwpc_transfer_mesh | 0 | 2023-08-14 | 2023-08-14 | - | 2023-08-14 | 10847 | n | absent | - | 7.2 |
| wasf3 | dwpc_transfer_mesh | 6 | 2023-02-14 | 2023-08-14 | - | 2023-08-14 | 10762 | n | absent | - | 6.7 |
| wasf3 | dwpc_transfer_mesh | 12 | 2022-08-14 | 2023-08-14 | - | 2023-08-14 | 10704 | n | absent | - | 6.5 |
| wasf3 | dwpc_transfer_mesh | 24 | 2021-08-14 | 2023-08-14 | - | 2023-08-14 | 10436 | n | absent | - | 5.4 |
| wasf3 | dwpc_transfer_mesh | 36 | 2020-08-14 | 2023-08-14 | - | 2023-08-14 | 9903 | n | absent | - | 6.0 |
| complement | popularity_transfer_mesh | 0 | 2021-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 11652 | y | ranked | 204 | 0.9 |
| complement | popularity_transfer_mesh | 6 | 2021-04-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 12038 | y | ranked | 279 | 0.9 |
| complement | popularity_transfer_mesh | 12 | 2020-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 12174 | y | ranked | 641 | 0.9 |
| complement | popularity_transfer_mesh | 24 | 2019-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 11413 | y | ranked | 906 | 0.8 |
| complement | popularity_transfer_mesh | 36 | 2018-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 11103 | y | ranked | 875 | 0.8 |
| complement | abc_transfer_mesh | 0 | 2021-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13231 | y | ranked | 80 | 6.4 |
| complement | abc_transfer_mesh | 6 | 2021-04-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13829 | y | ranked | 153 | 5.5 |
| complement | abc_transfer_mesh | 12 | 2020-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 14403 | y | ranked | 359 | 7.1 |
| complement | abc_transfer_mesh | 24 | 2019-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 14246 | y | ranked | 531 | 3.8 |
| complement | abc_transfer_mesh | 36 | 2018-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13928 | y | ranked | 522 | 3.6 |
| complement | dwpc_transfer_mesh | 0 | 2021-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13370 | y | ranked | 251 | 7.3 |
| complement | dwpc_transfer_mesh | 6 | 2021-04-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13956 | y | ranked | 274 | 6.3 |
| complement | dwpc_transfer_mesh | 12 | 2020-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 14514 | y | ranked | 1849 | 7.8 |
| complement | dwpc_transfer_mesh | 24 | 2019-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 14395 | y | ranked | 733 | 4.3 |
| complement | dwpc_transfer_mesh | 36 | 2018-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 14081 | y | ranked | 819 | 4.3 |
| muscle_mitochondria_pem | popularity_transfer_mesh | 0 | 2020-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 12050 | y | ranked | 589 | 0.8 |
| muscle_mitochondria_pem | popularity_transfer_mesh | 6 | 2020-01-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 11497 | y | ranked | 66 | 0.8 |
| muscle_mitochondria_pem | popularity_transfer_mesh | 12 | 2019-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 11347 | y | ranked | 66 | 0.8 |
| muscle_mitochondria_pem | popularity_transfer_mesh | 24 | 2018-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 11029 | y | ranked | 66 | 0.8 |
| muscle_mitochondria_pem | popularity_transfer_mesh | 36 | 2017-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 10708 | y | ranked | 64 | 0.7 |
| muscle_mitochondria_pem | abc_transfer_mesh | 0 | 2020-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14422 | y | ranked | 962 | 5.5 |
| muscle_mitochondria_pem | abc_transfer_mesh | 6 | 2020-01-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14303 | y | ranked | 70 | 3.8 |
| muscle_mitochondria_pem | abc_transfer_mesh | 12 | 2019-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14170 | y | ranked | 70 | 3.7 |
| muscle_mitochondria_pem | abc_transfer_mesh | 24 | 2018-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 13837 | y | ranked | 72 | 3.5 |
| muscle_mitochondria_pem | abc_transfer_mesh | 36 | 2017-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 13468 | y | ranked | 76 | 3.4 |
| muscle_mitochondria_pem | dwpc_transfer_mesh | 0 | 2020-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14537 | y | ranked | 3739 | 6.3 |
| muscle_mitochondria_pem | dwpc_transfer_mesh | 6 | 2020-01-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14446 | y | ranked | 107 | 4.4 |
| muscle_mitochondria_pem | dwpc_transfer_mesh | 12 | 2019-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14315 | y | ranked | 106 | 4.3 |
| muscle_mitochondria_pem | dwpc_transfer_mesh | 24 | 2018-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 13990 | y | ranked | 80 | 4.0 |
| muscle_mitochondria_pem | dwpc_transfer_mesh | 36 | 2017-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 13633 | y | ranked | 83 | 3.9 |
| blood_brain_barrier | popularity_transfer_mesh | 0 | 2020-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 12050 | y | absent | - | 0.7 |
| blood_brain_barrier | popularity_transfer_mesh | 6 | 2020-01-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 11497 | y | ranked | 1050 | 0.6 |
| blood_brain_barrier | popularity_transfer_mesh | 12 | 2019-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 11347 | y | ranked | 1122 | 0.6 |
| blood_brain_barrier | popularity_transfer_mesh | 24 | 2018-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 11029 | y | ranked | 1173 | 0.6 |
| blood_brain_barrier | popularity_transfer_mesh | 36 | 2017-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 10708 | y | ranked | 1222 | 0.6 |
| blood_brain_barrier | abc_transfer_mesh | 0 | 2020-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14545 | y | absent | - | 5.8 |
| blood_brain_barrier | abc_transfer_mesh | 6 | 2020-01-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14359 | y | ranked | 306 | 3.6 |
| blood_brain_barrier | abc_transfer_mesh | 12 | 2019-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14190 | y | ranked | 307 | 3.6 |
| blood_brain_barrier | abc_transfer_mesh | 24 | 2018-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 13855 | y | ranked | 307 | 3.4 |
| blood_brain_barrier | abc_transfer_mesh | 36 | 2017-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 13498 | y | ranked | 314 | 3.2 |
| blood_brain_barrier | dwpc_transfer_mesh | 0 | 2020-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14656 | y | absent | - | 6.4 |
| blood_brain_barrier | dwpc_transfer_mesh | 6 | 2020-01-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14505 | y | ranked | 798 | 4.1 |
| blood_brain_barrier | dwpc_transfer_mesh | 12 | 2019-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14337 | y | ranked | 772 | 4.1 |
| blood_brain_barrier | dwpc_transfer_mesh | 24 | 2018-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14009 | y | ranked | 758 | 3.9 |
| blood_brain_barrier | dwpc_transfer_mesh | 36 | 2017-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 13662 | y | ranked | 757 | 3.8 |
| tissue_t_cells | popularity_transfer_mesh | 0 | 2020-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 12212 | y | absent | - | 0.7 |
| tissue_t_cells | popularity_transfer_mesh | 6 | 2020-06-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 11942 | y | ranked | 75 | 0.7 |
| tissue_t_cells | popularity_transfer_mesh | 12 | 2019-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 11475 | y | ranked | 128 | 0.6 |
| tissue_t_cells | popularity_transfer_mesh | 24 | 2018-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 11152 | y | ranked | 128 | 0.6 |
| tissue_t_cells | popularity_transfer_mesh | 36 | 2017-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 10833 | y | ranked | 130 | 0.6 |
| tissue_t_cells | abc_transfer_mesh | 0 | 2020-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14326 | y | absent | - | 7.3 |
| tissue_t_cells | abc_transfer_mesh | 6 | 2020-06-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14569 | y | ranked | 23 | 5.3 |
| tissue_t_cells | abc_transfer_mesh | 12 | 2019-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14301 | y | ranked | 61 | 3.6 |
| tissue_t_cells | abc_transfer_mesh | 24 | 2018-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13990 | y | ranked | 63 | 3.6 |
| tissue_t_cells | abc_transfer_mesh | 36 | 2017-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13647 | y | ranked | 61 | 3.3 |
| tissue_t_cells | dwpc_transfer_mesh | 0 | 2020-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14415 | y | absent | - | 8.3 |
| tissue_t_cells | dwpc_transfer_mesh | 6 | 2020-06-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14685 | y | ranked | 1938 | 6.0 |
| tissue_t_cells | dwpc_transfer_mesh | 12 | 2019-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14444 | y | ranked | 474 | 4.2 |
| tissue_t_cells | dwpc_transfer_mesh | 24 | 2018-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14143 | y | ranked | 433 | 4.0 |
| tissue_t_cells | dwpc_transfer_mesh | 36 | 2017-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13810 | y | ranked | 441 | 3.9 |
| ebv_ms (unscored) | popularity_transfer_mesh | 0 | 1977-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 367 | y | absent | - | 0.8 |
| ebv_ms (unscored) | popularity_transfer_mesh | 6 | 1976-07-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 345 | y | absent | - | 0.8 |
| ebv_ms (unscored) | popularity_transfer_mesh | 12 | 1976-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 329 | y | absent | - | 0.8 |
| ebv_ms (unscored) | popularity_transfer_mesh | 24 | 1975-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 321 | y | absent | - | 0.8 |
| ebv_ms (unscored) | popularity_transfer_mesh | 36 | 1974-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 308 | y | absent | - | 0.8 |
| ebv_ms (unscored) | abc_transfer_mesh | 0 | 1977-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1198 | y | absent | - | 2.7 |
| ebv_ms (unscored) | abc_transfer_mesh | 6 | 1976-07-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1176 | y | absent | - | 2.6 |
| ebv_ms (unscored) | abc_transfer_mesh | 12 | 1976-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1135 | y | absent | - | 2.7 |
| ebv_ms (unscored) | abc_transfer_mesh | 24 | 1975-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1069 | y | absent | - | 2.5 |
| ebv_ms (unscored) | abc_transfer_mesh | 36 | 1974-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1042 | y | absent | - | 2.5 |
| ebv_ms (unscored) | dwpc_transfer_mesh | 0 | 1977-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1202 | y | absent | - | 1.0 |
| ebv_ms (unscored) | dwpc_transfer_mesh | 6 | 1976-07-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1180 | y | absent | - | 1.0 |
| ebv_ms (unscored) | dwpc_transfer_mesh | 12 | 1976-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1139 | y | absent | - | 1.0 |
| ebv_ms (unscored) | dwpc_transfer_mesh | 24 | 1975-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1075 | y | absent | - | 1.0 |
| ebv_ms (unscored) | dwpc_transfer_mesh | 36 | 1974-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1048 | y | absent | - | 1.0 |
| rituximab_mecfs (unscored) | popularity_transfer_mesh | 0 | 2013-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 1942 | y | absent | - | 0.4 |
| rituximab_mecfs (unscored) | popularity_transfer_mesh | 6 | 2013-04-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 1869 | y | absent | - | 0.4 |
| rituximab_mecfs (unscored) | popularity_transfer_mesh | 12 | 2012-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 1812 | y | absent | - | 0.4 |
| rituximab_mecfs (unscored) | popularity_transfer_mesh | 24 | 2011-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 1715 | y | absent | - | 0.3 |
| rituximab_mecfs (unscored) | popularity_transfer_mesh | 36 | 2010-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 1595 | y | absent | - | 0.3 |
| rituximab_mecfs (unscored) | abc_transfer_mesh | 0 | 2013-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3697 | y | absent | - | 2.5 |
| rituximab_mecfs (unscored) | abc_transfer_mesh | 6 | 2013-04-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3609 | y | absent | - | 2.4 |
| rituximab_mecfs (unscored) | abc_transfer_mesh | 12 | 2012-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3550 | y | absent | - | 2.3 |
| rituximab_mecfs (unscored) | abc_transfer_mesh | 24 | 2011-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3433 | y | absent | - | 2.2 |
| rituximab_mecfs (unscored) | abc_transfer_mesh | 36 | 2010-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3285 | y | absent | - | 2.2 |
| rituximab_mecfs (unscored) | dwpc_transfer_mesh | 0 | 2013-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3838 | y | absent | - | 2.9 |
| rituximab_mecfs (unscored) | dwpc_transfer_mesh | 6 | 2013-04-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3754 | y | absent | - | 2.8 |
| rituximab_mecfs (unscored) | dwpc_transfer_mesh | 12 | 2012-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3702 | y | absent | - | 2.8 |
| rituximab_mecfs (unscored) | dwpc_transfer_mesh | 24 | 2011-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3573 | y | absent | - | 2.7 |
| rituximab_mecfs (unscored) | dwpc_transfer_mesh | 36 | 2010-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3449 | y | absent | - | 2.5 |
