# Backtest 2026-09-07T22:20:26Z

methods: dwpc_mesh, abc_mesh, popularity_mesh; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_mesh@0m | 2 | 0.0002 | 0 | 0 | 0 | 1000000000 |
| abc_mesh@12m | 2 | 0.0001 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@0m | 2 | 0.0006 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@12m | 2 | 0.0001 | 0 | 0 | 0 | 1000000000 |
| popularity_mesh@0m | 2 | 0.0002 | 0 | 0 | 0 | 1000000000 |
| popularity_mesh@12m | 2 | 0.0007 | 0 | 0 | 0 | 3289 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_mesh@0m | 2 | 0.0002 | 0 | 0 | 0 | 1000000000 |
| abc_mesh@12m | 2 | 0.0001 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@0m | 2 | 0.0006 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@12m | 2 | 0.0001 | 0 | 0 | 0 | 1000000000 |
| popularity_mesh@0m | 2 | 0.0002 | 0 | 0 | 0 | 1000000000 |
| popularity_mesh@12m | 2 | 0.0007 | 0 | 0 | 0 | 3289 |

## Lead time (largest offset with rank <= 50)

| tag | dwpc_mesh | abc_mesh | popularity_mesh |
|---|---|---|---|
| microclots | - | - | - |
| viral_persistence | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| microclots | dwpc_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13682 | y | ranked | 815 | 21.3 |
| microclots | dwpc_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 7681 | y | ranked | 7290 | 9.4 |
| microclots | abc_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13214 | y | ranked | 2054 | 16.9 |
| microclots | abc_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 7681 | y | ranked | 5500 | 10.0 |
| microclots | popularity_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13996 | y | ranked | 2789 | 17.5 |
| microclots | popularity_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14614 | y | ranked | 3289 | 9.3 |
| viral_persistence | dwpc_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13935 | y | absent | - | 25.2 |
| viral_persistence | dwpc_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 0 | y | absent | - | 7.0 |
| viral_persistence | abc_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13654 | y | absent | - | 18.6 |
| viral_persistence | abc_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 0 | y | absent | - | 6.0 |
| viral_persistence | popularity_mesh | 0 | 2020-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 13403 | y | absent | - | 20.5 |
| viral_persistence | popularity_mesh | 12 | 2019-12-28 | 2020-12-31 | 2020-12-31 | 2021-06-23 | 14384 | y | ranked | 974 | 5.9 |
