# Backtest 2026-09-07T22:16:41Z

methods: dwpc_mesh, abc_mesh, popularity_mesh; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_mesh@0m | 1 | 0.0008 | 0 | 0 | 0 | 1255 |
| abc_mesh@12m | 1 | 0.0 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@0m | 1 | 0.0009 | 0 | 0 | 0 | 1110 |
| dwpc_mesh@12m | 1 | 0.0 | 0 | 0 | 0 | 1000000000 |
| popularity_mesh@0m | 1 | 0.0004 | 0 | 0 | 0 | 2789 |
| popularity_mesh@12m | 1 | 0.0003 | 0 | 0 | 0 | 3289 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_mesh@0m | 1 | 0.0008 | 0 | 0 | 0 | 1255 |
| abc_mesh@12m | 1 | 0.0 | 0 | 0 | 0 | 1000000000 |
| dwpc_mesh@0m | 1 | 0.0009 | 0 | 0 | 0 | 1110 |
| dwpc_mesh@12m | 1 | 0.0 | 0 | 0 | 0 | 1000000000 |
| popularity_mesh@0m | 1 | 0.0004 | 0 | 0 | 0 | 2789 |
| popularity_mesh@12m | 1 | 0.0003 | 0 | 0 | 0 | 3289 |

## Lead time (largest offset with rank <= 50)

| tag | dwpc_mesh | abc_mesh | popularity_mesh |
|---|---|---|---|
| microclots | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| microclots | dwpc_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 5572 | y | ranked | 1110 | 17.0 |
| microclots | dwpc_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 2074 | y | absent | - | 8.9 |
| microclots | abc_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 5155 | y | ranked | 1255 | 16.6 |
| microclots | abc_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 2074 | y | absent | - | 8.9 |
| microclots | popularity_mesh | 0 | 2021-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 13996 | y | ranked | 2789 | 16.7 |
| microclots | popularity_mesh | 12 | 2020-04-02 | 2021-04-02 | 2021-04-02 | 2021-08-23 | 14614 | y | ranked | 3289 | 8.6 |
