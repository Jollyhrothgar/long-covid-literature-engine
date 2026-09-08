# Backtest 2026-09-07T23:53:09Z

methods: popularity_mesh, abc_mesh, dwpc_mesh; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_mesh@0m | 12 | 0.0092 | 0 | 2 | 3 | 1000000000 |
| abc_mesh@6m | 12 | 0.0085 | 0 | 2 | 3 | 1000000000 |
| abc_mesh@12m | 12 | 0.001 | 0 | 0 | 1 | 1000000000 |
| abc_mesh@24m | 12 | 0.0 | 0 | 0 | 0 | 1000000000 |
| abc_mesh@36m | 12 | 0.0 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@0m | 12 | 0.0031 | 0 | 0 | 2 | 1000000000 |
| dwpc_mesh@6m | 12 | 0.0025 | 0 | 1 | 2 | 1000000000 |
| dwpc_mesh@12m | 12 | 0.0001 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@24m | 12 | 0.0 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@36m | 12 | 0.0 | 0 | 0 | 0 | 1000000000 |
| popularity_mesh@0m | 12 | 0.004 | 0 | 1 | 2 | 1000000000 |
| popularity_mesh@6m | 12 | 0.0185 | 1 | 2 | 8 | 184 |
| popularity_mesh@12m | 12 | 0.0079 | 0 | 2 | 7 | 180 |
| popularity_mesh@24m | 12 | 0.0076 | 0 | 2 | 7 | 192 |
| popularity_mesh@36m | 12 | 0.0077 | 0 | 2 | 7 | 183 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_mesh@0m | 11 | 0.01 | 0 | 2 | 3 | 2054 |
| abc_mesh@6m | 11 | 0.0092 | 0 | 2 | 3 | 3005 |
| abc_mesh@12m | 11 | 0.0011 | 0 | 0 | 1 | 1000000000 |
| abc_mesh@24m | 11 | 0.0 | 0 | 0 | 0 | 1000000000 |
| abc_mesh@36m | 11 | 0.0 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@0m | 11 | 0.0034 | 0 | 0 | 2 | 4015 |
| dwpc_mesh@6m | 11 | 0.0027 | 0 | 1 | 2 | 3987 |
| dwpc_mesh@12m | 11 | 0.0001 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@24m | 11 | 0.0 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@36m | 11 | 0.0 | 0 | 0 | 0 | 1000000000 |
| popularity_mesh@0m | 11 | 0.0043 | 0 | 1 | 2 | 12774 |
| popularity_mesh@6m | 11 | 0.0201 | 1 | 2 | 8 | 132 |
| popularity_mesh@12m | 11 | 0.0086 | 0 | 2 | 7 | 134 |
| popularity_mesh@24m | 11 | 0.0082 | 0 | 2 | 7 | 172 |
| popularity_mesh@36m | 11 | 0.0084 | 0 | 2 | 7 | 165 |

## Lead time (largest offset with rank <= 50)

| tag | popularity_mesh | abc_mesh | dwpc_mesh |
|---|---|---|---|
| microclots | - | - | - |
| viral_persistence | - | - | - |
| gpcr_autoantibodies | 36 | - | - |
| circulating_spike | - | - | - |
| gut_antigen_persistence | - | - | - |
| immune_profiling_cortisol_ebv | 0 | 6 | - |
| serotonin | - | - | - |
| wasf3 | - | - | - |
| complement | - | 0 | 6 |
| muscle_mitochondria_pem | - | - | - |
| blood_brain_barrier | - | - | - |
| tissue_t_cells | 36 | 6 | - |
| ebv_ms | - | - | - |
| rituximab_mecfs | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| microclots | popularity_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13996 | y | ranked | 2789 | 17.8 |
| microclots | popularity_mesh | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13760 | y | ranked | 3839 | 20.5 |
| microclots | popularity_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14614 | y | ranked | 3289 | 14.1 |
| microclots | popularity_mesh | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14384 | y | ranked | 3688 | 6.3 |
| microclots | popularity_mesh | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14041 | y | ranked | 4000 | 6.9 |
| microclots | abc_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13214 | y | ranked | 2054 | 24.3 |
| microclots | abc_mesh | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13662 | y | ranked | 3005 | 25.2 |
| microclots | abc_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 7681 | y | ranked | 5500 | 14.4 |
| microclots | abc_mesh | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 0 | y | absent | - | 6.3 |
| microclots | abc_mesh | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 0 | y | absent | - | 6.3 |
| microclots | dwpc_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13682 | y | ranked | 815 | 26.0 |
| microclots | dwpc_mesh | 6 | 2020-10-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13927 | y | ranked | 2066 | 23.1 |
| microclots | dwpc_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 7681 | y | ranked | 7290 | 12.4 |
| microclots | dwpc_mesh | 24 | 2019-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 0 | y | absent | - | 7.5 |
| microclots | dwpc_mesh | 36 | 2018-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 0 | y | absent | - | 7.3 |
| viral_persistence | popularity_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13403 | y | absent | - | 23.1 |
| viral_persistence | popularity_mesh | 6 | 2020-06-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14217 | y | ranked | 763 | 16.4 |
| viral_persistence | popularity_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14384 | y | ranked | 974 | 7.3 |
| viral_persistence | popularity_mesh | 24 | 2018-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14041 | y | ranked | 950 | 8.1 |
| viral_persistence | popularity_mesh | 36 | 2017-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13677 | y | ranked | 932 | 8.2 |
| viral_persistence | abc_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13654 | y | absent | - | 35.9 |
| viral_persistence | abc_mesh | 6 | 2020-06-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13618 | y | ranked | 889 | 23.4 |
| viral_persistence | abc_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 0 | y | absent | - | 7.7 |
| viral_persistence | abc_mesh | 24 | 2018-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 0 | y | absent | - | 7.5 |
| viral_persistence | abc_mesh | 36 | 2017-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 0 | y | absent | - | 7.9 |
| viral_persistence | dwpc_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13935 | y | absent | - | 32.5 |
| viral_persistence | dwpc_mesh | 6 | 2020-06-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13618 | y | ranked | 2080 | 14.0 |
| viral_persistence | dwpc_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 0 | y | absent | - | 5.0 |
| viral_persistence | dwpc_mesh | 24 | 2018-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 0 | y | absent | - | 4.6 |
| viral_persistence | dwpc_mesh | 36 | 2017-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 0 | y | absent | - | 4.7 |
| gpcr_autoantibodies | popularity_mesh | 0 | 2020-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 13865 | y | ranked | 802 | 15.9 |
| gpcr_autoantibodies | popularity_mesh | 6 | 2020-03-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14677 | y | ranked | 49 | 7.2 |
| gpcr_autoantibodies | popularity_mesh | 12 | 2019-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14384 | y | ranked | 48 | 4.8 |
| gpcr_autoantibodies | popularity_mesh | 24 | 2018-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 14041 | y | ranked | 50 | 4.8 |
| gpcr_autoantibodies | popularity_mesh | 36 | 2017-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 13677 | y | ranked | 50 | 5.4 |
| gpcr_autoantibodies | abc_mesh | 0 | 2020-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 13669 | y | ranked | 1287 | 22.2 |
| gpcr_autoantibodies | abc_mesh | 6 | 2020-03-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 0 | y | absent | - | 7.3 |
| gpcr_autoantibodies | abc_mesh | 12 | 2019-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 0 | y | absent | - | 4.7 |
| gpcr_autoantibodies | abc_mesh | 24 | 2018-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 0 | y | absent | - | 4.8 |
| gpcr_autoantibodies | abc_mesh | 36 | 2017-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 0 | y | absent | - | 4.7 |
| gpcr_autoantibodies | dwpc_mesh | 0 | 2020-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 13920 | y | ranked | 2851 | 21.2 |
| gpcr_autoantibodies | dwpc_mesh | 6 | 2020-03-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 0 | y | absent | - | 7.1 |
| gpcr_autoantibodies | dwpc_mesh | 12 | 2019-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 0 | y | absent | - | 4.7 |
| gpcr_autoantibodies | dwpc_mesh | 24 | 2018-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 0 | y | absent | - | 4.6 |
| gpcr_autoantibodies | dwpc_mesh | 36 | 2017-09-10 | 2020-09-10 | 2020-09-10 | 2021-04-16 | 0 | y | absent | - | 4.6 |
| circulating_spike | popularity_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 13906 | y | absent | - | 12.0 |
| circulating_spike | popularity_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14677 | y | ranked | 125 | 7.1 |
| circulating_spike | popularity_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14384 | y | ranked | 128 | 4.8 |
| circulating_spike | popularity_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 14041 | y | ranked | 122 | 4.7 |
| circulating_spike | popularity_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 13677 | y | ranked | 117 | 4.8 |
| circulating_spike | abc_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 13717 | y | absent | - | 16.8 |
| circulating_spike | abc_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 0 | y | absent | - | 7.0 |
| circulating_spike | abc_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 0 | y | absent | - | 4.7 |
| circulating_spike | abc_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 0 | y | absent | - | 4.6 |
| circulating_spike | abc_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 0 | y | absent | - | 4.7 |
| circulating_spike | dwpc_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 13929 | y | absent | - | 12.5 |
| circulating_spike | dwpc_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 0 | y | absent | - | 7.1 |
| circulating_spike | dwpc_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 0 | y | absent | - | 4.9 |
| circulating_spike | dwpc_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 0 | y | absent | - | 5.1 |
| circulating_spike | dwpc_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-06-16 | 0 | y | absent | - | 5.2 |
| gut_antigen_persistence | popularity_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 13906 | y | absent | - | 12.4 |
| gut_antigen_persistence | popularity_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14677 | y | ranked | 125 | 7.2 |
| gut_antigen_persistence | popularity_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14384 | y | ranked | 128 | 4.7 |
| gut_antigen_persistence | popularity_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 14041 | y | ranked | 122 | 4.7 |
| gut_antigen_persistence | popularity_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 13677 | y | ranked | 117 | 4.8 |
| gut_antigen_persistence | abc_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 13717 | y | absent | - | 12.0 |
| gut_antigen_persistence | abc_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 0 | y | absent | - | 7.0 |
| gut_antigen_persistence | abc_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 0 | y | absent | - | 4.8 |
| gut_antigen_persistence | abc_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 0 | y | absent | - | 4.6 |
| gut_antigen_persistence | abc_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 0 | y | absent | - | 4.9 |
| gut_antigen_persistence | dwpc_mesh | 0 | 2020-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 13929 | y | absent | - | 12.2 |
| gut_antigen_persistence | dwpc_mesh | 6 | 2020-03-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 0 | y | absent | - | 7.1 |
| gut_antigen_persistence | dwpc_mesh | 12 | 2019-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 0 | y | absent | - | 4.6 |
| gut_antigen_persistence | dwpc_mesh | 24 | 2018-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 0 | y | absent | - | 4.7 |
| gut_antigen_persistence | dwpc_mesh | 36 | 2017-09-02 | 2020-09-02 | 2020-09-02 | 2022-05-01 | 0 | y | absent | - | 4.5 |
| immune_profiling_cortisol_ebv | popularity_mesh | 0 | 2021-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13554 | y | ranked | 27 | 17.5 |
| immune_profiling_cortisol_ebv | popularity_mesh | 6 | 2021-01-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14496 | y | ranked | 52 | 16.6 |
| immune_profiling_cortisol_ebv | popularity_mesh | 12 | 2020-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14206 | y | ranked | 96 | 11.9 |
| immune_profiling_cortisol_ebv | popularity_mesh | 24 | 2019-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14384 | y | ranked | 192 | 5.0 |
| immune_profiling_cortisol_ebv | popularity_mesh | 36 | 2018-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 14041 | y | ranked | 183 | 5.2 |
| immune_profiling_cortisol_ebv | abc_mesh | 0 | 2021-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 12934 | y | ranked | 13 | 21.7 |
| immune_profiling_cortisol_ebv | abc_mesh | 6 | 2021-01-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13483 | y | ranked | 41 | 20.4 |
| immune_profiling_cortisol_ebv | abc_mesh | 12 | 2020-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13676 | y | ranked | 134 | 16.4 |
| immune_profiling_cortisol_ebv | abc_mesh | 24 | 2019-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 0 | y | absent | - | 4.9 |
| immune_profiling_cortisol_ebv | abc_mesh | 36 | 2018-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 0 | y | absent | - | 5.0 |
| immune_profiling_cortisol_ebv | dwpc_mesh | 0 | 2021-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13374 | y | ranked | 70 | 21.9 |
| immune_profiling_cortisol_ebv | dwpc_mesh | 6 | 2021-01-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13830 | y | ranked | 122 | 20.7 |
| immune_profiling_cortisol_ebv | dwpc_mesh | 12 | 2020-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 13678 | y | ranked | 2751 | 15.1 |
| immune_profiling_cortisol_ebv | dwpc_mesh | 24 | 2019-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 0 | y | absent | - | 4.8 |
| immune_profiling_cortisol_ebv | dwpc_mesh | 36 | 2018-07-01 | 2021-07-01 | 2021-07-01 | 2022-08-10 | 0 | y | absent | - | 4.8 |
| serotonin | popularity_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13879 | y | ranked | 129 | 17.0 |
| serotonin | popularity_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13654 | y | ranked | 196 | 15.7 |
| serotonin | popularity_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14540 | y | ranked | 386 | 9.7 |
| serotonin | popularity_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14384 | y | ranked | 433 | 4.8 |
| serotonin | popularity_mesh | 36 | 2018-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14041 | y | ranked | 424 | 4.9 |
| serotonin | abc_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13347 | y | ranked | 139 | 21.0 |
| serotonin | abc_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13642 | y | ranked | 253 | 22.6 |
| serotonin | abc_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 10622 | y | ranked | 614 | 11.7 |
| serotonin | abc_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 0 | y | absent | - | 5.1 |
| serotonin | abc_mesh | 36 | 2018-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 0 | y | absent | - | 5.0 |
| serotonin | dwpc_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 13626 | y | ranked | 224 | 21.0 |
| serotonin | dwpc_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 14153 | y | ranked | 3987 | 16.8 |
| serotonin | dwpc_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 10622 | y | ranked | 3145 | 9.7 |
| serotonin | dwpc_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 0 | y | absent | - | 4.7 |
| serotonin | dwpc_mesh | 36 | 2018-05-01 | 2021-05-01 | 2021-05-01 | 2023-10-16 | 0 | y | absent | - | 4.6 |
| wasf3 | popularity_mesh | 0 | 2023-08-14 | 2023-08-14 | - | 2023-08-14 | 11078 | n | absent | - | 18.7 |
| wasf3 | popularity_mesh | 6 | 2023-02-14 | 2023-08-14 | - | 2023-08-14 | 11141 | n | absent | - | 18.5 |
| wasf3 | popularity_mesh | 12 | 2022-08-14 | 2023-08-14 | - | 2023-08-14 | 10893 | n | absent | - | 18.7 |
| wasf3 | popularity_mesh | 24 | 2021-08-14 | 2023-08-14 | - | 2023-08-14 | 10419 | n | absent | - | 18.6 |
| wasf3 | popularity_mesh | 36 | 2020-08-14 | 2023-08-14 | - | 2023-08-14 | 9453 | n | absent | - | 18.4 |
| wasf3 | abc_mesh | 0 | 2023-08-14 | 2023-08-14 | - | 2023-08-14 | 10541 | n | absent | - | 23.8 |
| wasf3 | abc_mesh | 6 | 2023-02-14 | 2023-08-14 | - | 2023-08-14 | 10466 | n | absent | - | 23.5 |
| wasf3 | abc_mesh | 12 | 2022-08-14 | 2023-08-14 | - | 2023-08-14 | 10424 | n | absent | - | 23.4 |
| wasf3 | abc_mesh | 24 | 2021-08-14 | 2023-08-14 | - | 2023-08-14 | 10185 | n | absent | - | 23.4 |
| wasf3 | abc_mesh | 36 | 2020-08-14 | 2023-08-14 | - | 2023-08-14 | 9555 | n | absent | - | 21.9 |
| wasf3 | dwpc_mesh | 0 | 2023-08-14 | 2023-08-14 | - | 2023-08-14 | 10733 | n | absent | - | 24.6 |
| wasf3 | dwpc_mesh | 6 | 2023-02-14 | 2023-08-14 | - | 2023-08-14 | 10662 | n | absent | - | 24.3 |
| wasf3 | dwpc_mesh | 12 | 2022-08-14 | 2023-08-14 | - | 2023-08-14 | 10616 | n | absent | - | 23.7 |
| wasf3 | dwpc_mesh | 24 | 2021-08-14 | 2023-08-14 | - | 2023-08-14 | 10375 | n | absent | - | 23.2 |
| wasf3 | dwpc_mesh | 36 | 2020-08-14 | 2023-08-14 | - | 2023-08-14 | 9730 | n | absent | - | 22.1 |
| complement | popularity_mesh | 0 | 2021-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13070 | y | ranked | 12774 | 17.9 |
| complement | popularity_mesh | 6 | 2021-04-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13911 | y | ranked | 299 | 17.2 |
| complement | popularity_mesh | 12 | 2020-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13689 | y | ranked | 632 | 15.8 |
| complement | popularity_mesh | 24 | 2019-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 14384 | y | ranked | 1099 | 4.9 |
| complement | popularity_mesh | 36 | 2018-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 14041 | y | ranked | 1064 | 4.9 |
| complement | abc_mesh | 0 | 2021-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 12866 | y | ranked | 42 | 22.5 |
| complement | abc_mesh | 6 | 2021-04-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13362 | y | ranked | 109 | 21.0 |
| complement | abc_mesh | 12 | 2020-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13643 | y | ranked | 357 | 21.4 |
| complement | abc_mesh | 24 | 2019-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 0 | y | absent | - | 4.8 |
| complement | abc_mesh | 36 | 2018-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 0 | y | absent | - | 4.9 |
| complement | dwpc_mesh | 0 | 2021-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13093 | y | ranked | 60 | 23.6 |
| complement | dwpc_mesh | 6 | 2021-04-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 13625 | y | ranked | 50 | 21.8 |
| complement | dwpc_mesh | 12 | 2020-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 14014 | y | ranked | 1480 | 22.0 |
| complement | dwpc_mesh | 24 | 2019-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 0 | y | absent | - | 4.9 |
| complement | dwpc_mesh | 36 | 2018-10-21 | 2021-10-21 | 2021-10-21 | 2024-01-19 | 0 | y | absent | - | 4.8 |
| muscle_mitochondria_pem | popularity_mesh | 0 | 2020-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14206 | y | ranked | 1075 | 11.1 |
| muscle_mitochondria_pem | popularity_mesh | 6 | 2020-01-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14691 | y | ranked | 132 | 5.0 |
| muscle_mitochondria_pem | popularity_mesh | 12 | 2019-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14384 | y | ranked | 134 | 4.8 |
| muscle_mitochondria_pem | popularity_mesh | 24 | 2018-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 14041 | y | ranked | 134 | 4.9 |
| muscle_mitochondria_pem | popularity_mesh | 36 | 2017-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 13677 | y | ranked | 135 | 4.9 |
| muscle_mitochondria_pem | abc_mesh | 0 | 2020-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 13676 | y | ranked | 1062 | 14.9 |
| muscle_mitochondria_pem | abc_mesh | 6 | 2020-01-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 0 | y | absent | - | 4.8 |
| muscle_mitochondria_pem | abc_mesh | 12 | 2019-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 0 | y | absent | - | 5.0 |
| muscle_mitochondria_pem | abc_mesh | 24 | 2018-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 0 | y | absent | - | 4.9 |
| muscle_mitochondria_pem | abc_mesh | 36 | 2017-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 0 | y | absent | - | 4.9 |
| muscle_mitochondria_pem | dwpc_mesh | 0 | 2020-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 13678 | y | ranked | 4015 | 14.7 |
| muscle_mitochondria_pem | dwpc_mesh | 6 | 2020-01-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 0 | y | absent | - | 5.0 |
| muscle_mitochondria_pem | dwpc_mesh | 12 | 2019-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 0 | y | absent | - | 4.8 |
| muscle_mitochondria_pem | dwpc_mesh | 24 | 2018-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 0 | y | absent | - | 4.8 |
| muscle_mitochondria_pem | dwpc_mesh | 36 | 2017-07-01 | 2020-07-01 | 2020-07-01 | 2024-01-04 | 0 | y | absent | - | 4.8 |
| blood_brain_barrier | popularity_mesh | 0 | 2020-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14061 | y | absent | - | 12.1 |
| blood_brain_barrier | popularity_mesh | 6 | 2020-01-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14691 | y | ranked | 184 | 4.9 |
| blood_brain_barrier | popularity_mesh | 12 | 2019-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14384 | y | ranked | 180 | 4.8 |
| blood_brain_barrier | popularity_mesh | 24 | 2018-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 14041 | y | ranked | 172 | 4.8 |
| blood_brain_barrier | popularity_mesh | 36 | 2017-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 13677 | y | ranked | 165 | 4.6 |
| blood_brain_barrier | abc_mesh | 0 | 2020-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 13692 | y | absent | - | 16.4 |
| blood_brain_barrier | abc_mesh | 6 | 2020-01-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 0 | y | absent | - | 4.6 |
| blood_brain_barrier | abc_mesh | 12 | 2019-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 0 | y | absent | - | 4.6 |
| blood_brain_barrier | abc_mesh | 24 | 2018-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 0 | y | absent | - | 4.6 |
| blood_brain_barrier | abc_mesh | 36 | 2017-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 0 | y | absent | - | 4.6 |
| blood_brain_barrier | dwpc_mesh | 0 | 2020-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 13994 | y | absent | - | 12.4 |
| blood_brain_barrier | dwpc_mesh | 6 | 2020-01-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 0 | y | absent | - | 4.5 |
| blood_brain_barrier | dwpc_mesh | 12 | 2019-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 0 | y | absent | - | 4.7 |
| blood_brain_barrier | dwpc_mesh | 24 | 2018-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 0 | y | absent | - | 4.6 |
| blood_brain_barrier | dwpc_mesh | 36 | 2017-07-28 | 2020-07-28 | 2020-07-28 | 2024-02-22 | 0 | y | absent | - | 4.6 |
| tissue_t_cells | popularity_mesh | 0 | 2020-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13425 | y | absent | - | 15.9 |
| tissue_t_cells | popularity_mesh | 6 | 2020-06-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14228 | y | ranked | 7 | 11.0 |
| tissue_t_cells | popularity_mesh | 12 | 2019-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14384 | y | ranked | 34 | 4.7 |
| tissue_t_cells | popularity_mesh | 24 | 2018-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 14041 | y | ranked | 32 | 4.8 |
| tissue_t_cells | popularity_mesh | 36 | 2017-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13677 | y | ranked | 31 | 4.7 |
| tissue_t_cells | abc_mesh | 0 | 2020-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13589 | y | absent | - | 21.8 |
| tissue_t_cells | abc_mesh | 6 | 2020-06-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13555 | y | ranked | 16 | 14.6 |
| tissue_t_cells | abc_mesh | 12 | 2019-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 0 | y | absent | - | 4.6 |
| tissue_t_cells | abc_mesh | 24 | 2018-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 0 | y | absent | - | 4.7 |
| tissue_t_cells | abc_mesh | 36 | 2017-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 0 | y | absent | - | 4.7 |
| tissue_t_cells | dwpc_mesh | 0 | 2020-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13949 | y | absent | - | 22.5 |
| tissue_t_cells | dwpc_mesh | 6 | 2020-06-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 13555 | y | ranked | 1818 | 11.1 |
| tissue_t_cells | dwpc_mesh | 12 | 2019-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 0 | y | absent | - | 4.7 |
| tissue_t_cells | dwpc_mesh | 24 | 2018-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 0 | y | absent | - | 4.6 |
| tissue_t_cells | dwpc_mesh | 36 | 2017-12-23 | 2020-12-23 | 2020-12-23 | 2024-07-03 | 0 | y | absent | - | 4.6 |
| ebv_ms (unscored) | popularity_mesh | 0 | 1977-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1818 | y | absent | - | 16.7 |
| ebv_ms (unscored) | popularity_mesh | 6 | 1976-07-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1753 | y | absent | - | 16.5 |
| ebv_ms (unscored) | popularity_mesh | 12 | 1976-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1777 | y | absent | - | 16.5 |
| ebv_ms (unscored) | popularity_mesh | 24 | 1975-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1744 | y | absent | - | 16.6 |
| ebv_ms (unscored) | popularity_mesh | 36 | 1974-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1767 | y | absent | - | 16.5 |
| ebv_ms (unscored) | abc_mesh | 0 | 1977-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1870 | y | absent | - | 18.5 |
| ebv_ms (unscored) | abc_mesh | 6 | 1976-07-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1859 | y | absent | - | 18.6 |
| ebv_ms (unscored) | abc_mesh | 12 | 1976-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1831 | y | absent | - | 18.8 |
| ebv_ms (unscored) | abc_mesh | 24 | 1975-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1802 | y | absent | - | 19.1 |
| ebv_ms (unscored) | abc_mesh | 36 | 1974-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1825 | y | absent | - | 18.2 |
| ebv_ms (unscored) | dwpc_mesh | 0 | 1977-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1872 | y | absent | - | 17.0 |
| ebv_ms (unscored) | dwpc_mesh | 6 | 1976-07-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1861 | y | absent | - | 16.8 |
| ebv_ms (unscored) | dwpc_mesh | 12 | 1976-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1834 | y | absent | - | 16.7 |
| ebv_ms (unscored) | dwpc_mesh | 24 | 1975-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1813 | y | absent | - | 16.8 |
| ebv_ms (unscored) | dwpc_mesh | 36 | 1974-01-01 | 1977-01-01 | 1977-01-01 | 2022-01-21 | 1838 | y | absent | - | 16.3 |
| rituximab_mecfs (unscored) | popularity_mesh | 0 | 2013-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3878 | y | absent | - | 17.8 |
| rituximab_mecfs (unscored) | popularity_mesh | 6 | 2013-04-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3895 | y | absent | - | 18.9 |
| rituximab_mecfs (unscored) | popularity_mesh | 12 | 2012-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3750 | y | absent | - | 18.6 |
| rituximab_mecfs (unscored) | popularity_mesh | 24 | 2011-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3617 | y | absent | - | 17.8 |
| rituximab_mecfs (unscored) | popularity_mesh | 36 | 2010-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3470 | y | absent | - | 17.8 |
| rituximab_mecfs (unscored) | abc_mesh | 0 | 2013-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3732 | y | absent | - | 19.8 |
| rituximab_mecfs (unscored) | abc_mesh | 6 | 2013-04-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3640 | y | absent | - | 19.7 |
| rituximab_mecfs (unscored) | abc_mesh | 12 | 2012-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3577 | y | absent | - | 19.6 |
| rituximab_mecfs (unscored) | abc_mesh | 24 | 2011-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3443 | y | absent | - | 19.6 |
| rituximab_mecfs (unscored) | abc_mesh | 36 | 2010-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3294 | y | absent | - | 19.9 |
| rituximab_mecfs (unscored) | dwpc_mesh | 0 | 2013-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3818 | y | absent | - | 20.4 |
| rituximab_mecfs (unscored) | dwpc_mesh | 6 | 2013-04-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3740 | y | absent | - | 20.6 |
| rituximab_mecfs (unscored) | dwpc_mesh | 12 | 2012-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3679 | y | absent | - | 20.1 |
| rituximab_mecfs (unscored) | dwpc_mesh | 24 | 2011-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3539 | y | absent | - | 20.0 |
| rituximab_mecfs (unscored) | dwpc_mesh | 36 | 2010-10-03 | 2013-10-03 | 2013-10-03 | 2011-10-19 | 3429 | y | absent | - | 19.8 |
