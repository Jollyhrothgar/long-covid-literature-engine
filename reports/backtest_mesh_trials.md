# Backtest 2026-09-08T20:20:27Z

methods: popularity_transfer_mesh, abc_transfer_mesh, dwpc_transfer_mesh, popularity_mesh; offsets in months before the anchor; anchor = disclosure

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_mesh@6m | 49 | 0.0071 | 1 | 3 | 9 | 1000000000 |
| abc_transfer_mesh@12m | 51 | 0.008 | 1 | 5 | 13 | 1000000000 |
| abc_transfer_mesh@24m | 58 | 0.009 | 1 | 5 | 17 | 561 |
| abc_transfer_mesh@36m | 67 | 0.008 | 1 | 7 | 16 | 657 |
| dwpc_transfer_mesh@6m | 49 | 0.0064 | 1 | 3 | 8 | 1000000000 |
| dwpc_transfer_mesh@12m | 51 | 0.0065 | 1 | 4 | 13 | 1000000000 |
| dwpc_transfer_mesh@24m | 58 | 0.0227 | 1 | 3 | 13 | 636 |
| dwpc_transfer_mesh@36m | 67 | 0.0101 | 2 | 4 | 15 | 697 |
| popularity_mesh@6m | 49 | 0.0057 | 1 | 3 | 12 | 1000000000 |
| popularity_mesh@12m | 51 | 0.0062 | 1 | 2 | 15 | 1378 |
| popularity_mesh@24m | 58 | 0.0057 | 0 | 3 | 15 | 783 |
| popularity_mesh@36m | 67 | 0.0061 | 0 | 6 | 17 | 653 |
| popularity_transfer_mesh@6m | 49 | 0.024 | 1 | 3 | 13 | 1000000000 |
| popularity_transfer_mesh@12m | 51 | 0.0236 | 1 | 3 | 14 | 1000000000 |
| popularity_transfer_mesh@24m | 58 | 0.0172 | 3 | 5 | 14 | 650 |
| popularity_transfer_mesh@36m | 67 | 0.0115 | 3 | 7 | 18 | 559 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_mesh@6m | 49 | 0.0071 | 1 | 3 | 9 | 1000000000 |
| abc_transfer_mesh@12m | 51 | 0.008 | 1 | 5 | 13 | 1000000000 |
| abc_transfer_mesh@24m | 58 | 0.009 | 1 | 5 | 17 | 561 |
| abc_transfer_mesh@36m | 67 | 0.008 | 1 | 7 | 16 | 657 |
| dwpc_transfer_mesh@6m | 49 | 0.0064 | 1 | 3 | 8 | 1000000000 |
| dwpc_transfer_mesh@12m | 51 | 0.0065 | 1 | 4 | 13 | 1000000000 |
| dwpc_transfer_mesh@24m | 58 | 0.0227 | 1 | 3 | 13 | 636 |
| dwpc_transfer_mesh@36m | 67 | 0.0101 | 2 | 4 | 15 | 697 |
| popularity_mesh@6m | 49 | 0.0057 | 1 | 3 | 12 | 1000000000 |
| popularity_mesh@12m | 51 | 0.0062 | 1 | 2 | 15 | 1378 |
| popularity_mesh@24m | 58 | 0.0057 | 0 | 3 | 15 | 783 |
| popularity_mesh@36m | 67 | 0.0061 | 0 | 6 | 17 | 653 |
| popularity_transfer_mesh@6m | 49 | 0.024 | 1 | 3 | 13 | 1000000000 |
| popularity_transfer_mesh@12m | 51 | 0.0236 | 1 | 3 | 14 | 1000000000 |
| popularity_transfer_mesh@24m | 58 | 0.0172 | 3 | 5 | 14 | 650 |
| popularity_transfer_mesh@36m | 67 | 0.0115 | 3 | 7 | 18 | 559 |

## Lead time (largest offset with rank <= 50)

| tag | popularity_transfer_mesh | abc_transfer_mesh | dwpc_transfer_mesh | popularity_mesh |
|---|---|---|---|---|
| trial_pasc_D000090983 | - | - | - | - |
| trial_pasc_D000090982 | - | - | - | - |
| trial_pasc_D019438 | 24 | 24 | 24 | - |
| trial_pasc_D000086663 | - | - | - | - |
| trial_pasc_D000077550 | - | - | - | - |
| trial_pasc_D016756 | - | - | - | - |
| trial_pasc_D000305 | - | - | - | - |
| trial_pasc_D000077408 | - | - | - | - |
| trial_pasc_D009271 | - | - | - | - |
| trial_pasc_D001688 | - | - | - | - |
| trial_pasc_D020123 | - | - | - | - |
| trial_pasc_D015738 | - | - | - | - |
| trial_pasc_D000069059 | - | - | - | - |
| trial_pasc_D000547 | - | - | - | - |
| trial_pasc_D016666 | - | - | - | - |
| trial_pasc_D000077483 | - | - | - | - |
| trial_pasc_D008687 | - | - | 36 | - |
| trial_pasc_D000077592 | - | - | - | - |
| trial_pasc_D013654 | - | - | - | - |
| trial_pasc_D010889 | - | - | - | - |
| trial_pasc_D000090984 | - | - | - | - |
| trial_pasc_D000090985 | - | - | - | - |
| trial_pasc_D000068579 | - | - | - | - |
| trial_pasc_D011239 | 36 | 36 | - | 36 |
| trial_pasc_D008094 | - | - | - | - |
| trial_pasc_D000077330 | - | - | - | - |
| trial_pasc_D007136 | 36 | 36 | - | 36 |
| trial_pasc_D017332 | - | - | - | - |
| trial_pasc_D008550 | 36 | 36 | 36 | 36 |
| trial_pasc_D009243 | - | - | - | - |
| trial_pasc_D011206 | - | - | - | - |
| trial_pasc_D012964 | - | - | - | - |
| trial_pasc_D014612 | 12 | 36 | 12 | 36 |
| trial_pasc_D012965 | - | - | - | - |
| trial_pasc_D000078784 | - | - | - | - |
| trial_pasc_D003474 | - | 12 | 12 | - |
| trial_pasc_D015636 | - | - | - | - |
| trial_pasc_D000068877 | - | - | - | - |
| trial_pasc_D000069285 | - | - | - | - |
| trial_pasc_D011562 | - | - | - | - |
| trial_pasc_D008790 | - | - | - | - |
| trial_pasc_D024482 | - | - | - | - |
| trial_pasc_D002762 | 6 | 12 | 6 | 6 |
| trial_pasc_D010868 | - | - | - | - |
| trial_pasc_D001241 | 24 | 24 | - | - |
| trial_pasc_D021122 | - | - | - | - |
| trial_pasc_D019808 | - | - | - | - |
| trial_pasc_D009536 | - | - | - | - |
| trial_pasc_D000077594 | - | - | - | - |
| trial_pasc_D010431 | - | - | - | - |
| trial_pasc_D005419 | - | - | - | - |
| trial_pasc_D000493 | - | - | - | - |
| trial_pasc_D001507 | - | - | - | - |
| trial_pasc_D053590 | 36 | 36 | 36 | - |
| trial_pasc_D008775 | - | - | - | - |
| trial_pasc_D012450 | - | - | - | - |
| trial_pasc_D000069583 | 36 | 36 | 24 | 36 |
| trial_pasc_D012333 | - | - | - | - |
| trial_pasc_D000077559 | - | - | - | - |
| trial_pasc_D000069450 | - | - | - | - |
| trial_pasc_D015118 | - | - | - | - |
| trial_pasc_D011729 | - | - | - | - |
| trial_pasc_D000068698 | 12 | 12 | 12 | 6 |
| trial_pasc_D003078 | - | - | - | - |
| trial_pasc_D011241 | - | - | - | - |
| trial_pasc_D019819 | - | - | - | - |
| trial_pasc_D007649 | 36 | - | - | - |
| trial_pasc_D003401 | - | - | - | - |
| trial_pasc_D000068258 | - | - | - | - |
| trial_pasc_D000098860 | - | - | - | - |
| trial_pasc_D059648 | - | - | - | - |
| trial_pasc_D008012 | 36 | 36 | 36 | 36 |
| trial_pasc_D002331 | - | - | - | - |
| trial_pasc_D000068180 | - | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| trial_pasc_D000090983 | popularity_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1318 | y | absent | - | 0.7 |
| trial_pasc_D000090983 | popularity_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1250 | y | absent | - | 0.8 |
| trial_pasc_D000090983 | popularity_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1204 | y | absent | - | 0.7 |
| trial_pasc_D000090983 | popularity_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1178 | y | absent | - | 0.6 |
| trial_pasc_D000090983 | abc_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1363 | y | absent | - | 2.8 |
| trial_pasc_D000090983 | abc_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1265 | y | absent | - | 1.9 |
| trial_pasc_D000090983 | abc_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1174 | y | absent | - | 1.3 |
| trial_pasc_D000090983 | abc_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1162 | y | absent | - | 1.2 |
| trial_pasc_D000090983 | dwpc_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1448 | y | absent | - | 1.2 |
| trial_pasc_D000090983 | dwpc_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1378 | y | absent | - | 1.1 |
| trial_pasc_D000090983 | dwpc_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1281 | y | absent | - | 1.0 |
| trial_pasc_D000090983 | dwpc_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1258 | y | absent | - | 1.1 |
| trial_pasc_D000090983 | popularity_mesh | 6 | 2020-11-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1562 | y | absent | - | 0.4 |
| trial_pasc_D000090983 | popularity_mesh | 12 | 2020-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1615 | y | absent | - | 0.4 |
| trial_pasc_D000090983 | popularity_mesh | 24 | 2019-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1597 | y | absent | - | 0.4 |
| trial_pasc_D000090983 | popularity_mesh | 36 | 2018-05-28 | 2021-05-28 | 2021-10-27 | 2021-05-28 | 1575 | y | absent | - | 0.4 |
| trial_pasc_D000090982 | popularity_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1318 | y | absent | - | 0.8 |
| trial_pasc_D000090982 | popularity_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1250 | y | absent | - | 0.7 |
| trial_pasc_D000090982 | popularity_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1204 | y | absent | - | 0.7 |
| trial_pasc_D000090982 | popularity_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1178 | y | absent | - | 0.7 |
| trial_pasc_D000090982 | abc_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1363 | y | absent | - | 1.0 |
| trial_pasc_D000090982 | abc_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1265 | y | absent | - | 0.8 |
| trial_pasc_D000090982 | abc_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1174 | y | absent | - | 0.8 |
| trial_pasc_D000090982 | abc_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1162 | y | absent | - | 0.8 |
| trial_pasc_D000090982 | dwpc_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1448 | y | absent | - | 1.1 |
| trial_pasc_D000090982 | dwpc_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1378 | y | absent | - | 0.9 |
| trial_pasc_D000090982 | dwpc_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1281 | y | absent | - | 0.9 |
| trial_pasc_D000090982 | dwpc_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1258 | y | absent | - | 0.8 |
| trial_pasc_D000090982 | popularity_mesh | 6 | 2020-11-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1562 | y | absent | - | 0.4 |
| trial_pasc_D000090982 | popularity_mesh | 12 | 2020-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1615 | y | absent | - | 0.5 |
| trial_pasc_D000090982 | popularity_mesh | 24 | 2019-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1597 | y | absent | - | 0.4 |
| trial_pasc_D000090982 | popularity_mesh | 36 | 2018-05-28 | 2021-05-28 | 2021-05-29 | 2021-05-28 | 1575 | y | absent | - | 0.4 |
| trial_pasc_D019438 | popularity_transfer_mesh | 6 | 2022-04-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1314 | y | known | - | 0.9 |
| trial_pasc_D019438 | popularity_transfer_mesh | 12 | 2021-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1322 | y | known | - | 0.9 |
| trial_pasc_D019438 | popularity_transfer_mesh | 24 | 2020-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1311 | y | ranked | 4 | 0.8 |
| trial_pasc_D019438 | popularity_transfer_mesh | 36 | 2019-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1214 | y | ranked | 230 | 0.7 |
| trial_pasc_D019438 | abc_transfer_mesh | 6 | 2022-04-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1236 | y | known | - | 2.3 |
| trial_pasc_D019438 | abc_transfer_mesh | 12 | 2021-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1291 | y | known | - | 2.2 |
| trial_pasc_D019438 | abc_transfer_mesh | 24 | 2020-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1349 | y | ranked | 7 | 2.8 |
| trial_pasc_D019438 | abc_transfer_mesh | 36 | 2019-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1190 | y | ranked | 572 | 1.5 |
| trial_pasc_D019438 | dwpc_transfer_mesh | 6 | 2022-04-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1336 | y | known | - | 3.6 |
| trial_pasc_D019438 | dwpc_transfer_mesh | 12 | 2021-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1399 | y | known | - | 1.9 |
| trial_pasc_D019438 | dwpc_transfer_mesh | 24 | 2020-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1438 | y | ranked | 1 | 1.3 |
| trial_pasc_D019438 | dwpc_transfer_mesh | 36 | 2019-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1309 | y | ranked | 659 | 1.1 |
| trial_pasc_D019438 | popularity_mesh | 6 | 2022-04-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1555 | y | known | - | 0.5 |
| trial_pasc_D019438 | popularity_mesh | 12 | 2021-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1556 | y | known | - | 0.5 |
| trial_pasc_D019438 | popularity_mesh | 24 | 2020-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1569 | y | ranked | 373 | 0.4 |
| trial_pasc_D019438 | popularity_mesh | 36 | 2019-10-19 | 2022-10-19 | 2021-06-06 | 2022-10-19 | 1597 | y | ranked | 401 | 0.4 |
| trial_pasc_D000086663 | popularity_transfer_mesh | 6 | 2020-09-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1302 | y | absent | - | 0.8 |
| trial_pasc_D000086663 | popularity_transfer_mesh | 12 | 2020-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1225 | y | absent | - | 0.8 |
| trial_pasc_D000086663 | popularity_transfer_mesh | 24 | 2019-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1201 | y | absent | - | 0.7 |
| trial_pasc_D000086663 | popularity_transfer_mesh | 36 | 2018-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1172 | y | absent | - | 0.8 |
| trial_pasc_D000086663 | abc_transfer_mesh | 6 | 2020-09-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1343 | y | absent | - | 2.6 |
| trial_pasc_D000086663 | abc_transfer_mesh | 12 | 2020-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1201 | y | absent | - | 1.7 |
| trial_pasc_D000086663 | abc_transfer_mesh | 24 | 2019-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1158 | y | absent | - | 1.3 |
| trial_pasc_D000086663 | abc_transfer_mesh | 36 | 2018-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1141 | y | absent | - | 1.2 |
| trial_pasc_D000086663 | dwpc_transfer_mesh | 6 | 2020-09-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1423 | y | absent | - | 2.6 |
| trial_pasc_D000086663 | dwpc_transfer_mesh | 12 | 2020-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1320 | y | absent | - | 1.1 |
| trial_pasc_D000086663 | dwpc_transfer_mesh | 24 | 2019-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1270 | y | absent | - | 1.0 |
| trial_pasc_D000086663 | dwpc_transfer_mesh | 36 | 2018-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1250 | y | absent | - | 1.0 |
| trial_pasc_D000086663 | popularity_mesh | 6 | 2020-09-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1573 | y | absent | - | 0.5 |
| trial_pasc_D000086663 | popularity_mesh | 12 | 2020-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1616 | y | absent | - | 0.4 |
| trial_pasc_D000086663 | popularity_mesh | 24 | 2019-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1597 | y | absent | - | 0.4 |
| trial_pasc_D000086663 | popularity_mesh | 36 | 2018-03-08 | 2021-03-08 | 2020-11-04 | 2021-03-08 | 1575 | y | absent | - | 0.4 |
| trial_pasc_D000077550 | popularity_transfer_mesh | 6 | 2022-12-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1284 | y | absent | - | 1.0 |
| trial_pasc_D000077550 | popularity_transfer_mesh | 12 | 2022-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1299 | y | absent | - | 1.0 |
| trial_pasc_D000077550 | popularity_transfer_mesh | 24 | 2021-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1325 | y | ranked | 98 | 0.8 |
| trial_pasc_D000077550 | popularity_transfer_mesh | 36 | 2020-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1265 | y | ranked | 114 | 0.9 |
| trial_pasc_D000077550 | abc_transfer_mesh | 6 | 2022-12-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1183 | y | absent | - | 2.5 |
| trial_pasc_D000077550 | abc_transfer_mesh | 12 | 2022-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1211 | y | absent | - | 2.4 |
| trial_pasc_D000077550 | abc_transfer_mesh | 24 | 2021-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1295 | y | ranked | 322 | 1.9 |
| trial_pasc_D000077550 | abc_transfer_mesh | 36 | 2020-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1286 | y | ranked | 282 | 2.4 |
| trial_pasc_D000077550 | dwpc_transfer_mesh | 6 | 2022-12-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1293 | y | absent | - | 3.7 |
| trial_pasc_D000077550 | dwpc_transfer_mesh | 12 | 2022-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1326 | y | absent | - | 2.3 |
| trial_pasc_D000077550 | dwpc_transfer_mesh | 24 | 2021-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1388 | y | ranked | 301 | 1.4 |
| trial_pasc_D000077550 | dwpc_transfer_mesh | 36 | 2020-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1379 | y | ranked | 371 | 1.2 |
| trial_pasc_D000077550 | popularity_mesh | 6 | 2022-12-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1477 | y | absent | - | 0.6 |
| trial_pasc_D000077550 | popularity_mesh | 12 | 2022-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1534 | y | absent | - | 0.5 |
| trial_pasc_D000077550 | popularity_mesh | 24 | 2021-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1596 | y | ranked | 260 | 0.5 |
| trial_pasc_D000077550 | popularity_mesh | 36 | 2020-06-14 | 2023-06-14 | 2026-02-18 | 2023-06-14 | 1603 | y | ranked | 287 | 0.4 |
| trial_pasc_D016756 | popularity_transfer_mesh | 6 | 2023-09-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1267 | y | known | - | 1.1 |
| trial_pasc_D016756 | popularity_transfer_mesh | 12 | 2023-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1277 | y | known | - | 1.0 |
| trial_pasc_D016756 | popularity_transfer_mesh | 24 | 2022-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1315 | y | known | - | 1.0 |
| trial_pasc_D016756 | popularity_transfer_mesh | 36 | 2021-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1323 | y | known | - | 0.8 |
| trial_pasc_D016756 | abc_transfer_mesh | 6 | 2023-09-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1173 | y | known | - | 2.7 |
| trial_pasc_D016756 | abc_transfer_mesh | 12 | 2023-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1174 | y | known | - | 2.6 |
| trial_pasc_D016756 | abc_transfer_mesh | 24 | 2022-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1236 | y | known | - | 2.2 |
| trial_pasc_D016756 | abc_transfer_mesh | 36 | 2021-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1288 | y | known | - | 2.1 |
| trial_pasc_D016756 | dwpc_transfer_mesh | 6 | 2023-09-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1274 | y | known | - | 2.0 |
| trial_pasc_D016756 | dwpc_transfer_mesh | 12 | 2023-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1280 | y | known | - | 1.8 |
| trial_pasc_D016756 | dwpc_transfer_mesh | 24 | 2022-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1339 | y | known | - | 1.9 |
| trial_pasc_D016756 | dwpc_transfer_mesh | 36 | 2021-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1380 | y | known | - | 2.5 |
| trial_pasc_D016756 | popularity_mesh | 6 | 2023-09-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1485 | y | known | - | 0.5 |
| trial_pasc_D016756 | popularity_mesh | 12 | 2023-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1522 | y | known | - | 0.5 |
| trial_pasc_D016756 | popularity_mesh | 24 | 2022-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1561 | y | known | - | 0.5 |
| trial_pasc_D016756 | popularity_mesh | 36 | 2021-03-11 | 2024-03-11 | 2020-09-06 | 2024-03-11 | 1622 | y | known | - | 0.5 |
| trial_pasc_D000305 | popularity_transfer_mesh | 6 | 2020-07-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1279 | y | absent | - | 1.0 |
| trial_pasc_D000305 | popularity_transfer_mesh | 12 | 2020-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1217 | y | absent | - | 0.8 |
| trial_pasc_D000305 | popularity_transfer_mesh | 24 | 2019-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1194 | y | absent | - | 0.7 |
| trial_pasc_D000305 | popularity_transfer_mesh | 36 | 2018-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1166 | y | absent | - | 0.8 |
| trial_pasc_D000305 | abc_transfer_mesh | 6 | 2020-07-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1304 | y | absent | - | 2.5 |
| trial_pasc_D000305 | abc_transfer_mesh | 12 | 2020-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1188 | y | absent | - | 1.4 |
| trial_pasc_D000305 | abc_transfer_mesh | 24 | 2019-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1163 | y | absent | - | 1.3 |
| trial_pasc_D000305 | abc_transfer_mesh | 36 | 2018-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1135 | y | absent | - | 1.7 |
| trial_pasc_D000305 | dwpc_transfer_mesh | 6 | 2020-07-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1402 | y | absent | - | 1.6 |
| trial_pasc_D000305 | dwpc_transfer_mesh | 12 | 2020-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1301 | y | absent | - | 1.5 |
| trial_pasc_D000305 | dwpc_transfer_mesh | 24 | 2019-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1267 | y | absent | - | 1.2 |
| trial_pasc_D000305 | dwpc_transfer_mesh | 36 | 2018-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1242 | y | absent | - | 1.2 |
| trial_pasc_D000305 | popularity_mesh | 6 | 2020-07-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1593 | y | absent | - | 0.5 |
| trial_pasc_D000305 | popularity_mesh | 12 | 2020-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1616 | y | absent | - | 0.6 |
| trial_pasc_D000305 | popularity_mesh | 24 | 2019-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1597 | y | absent | - | 0.6 |
| trial_pasc_D000305 | popularity_mesh | 36 | 2018-01-10 | 2021-01-10 | 2020-08-05 | 2021-01-10 | 1575 | y | absent | - | 0.5 |
| trial_pasc_D000077408 | popularity_transfer_mesh | 6 | 2024-01-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1255 | y | known | - | 1.5 |
| trial_pasc_D000077408 | popularity_transfer_mesh | 12 | 2023-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1277 | y | known | - | 1.4 |
| trial_pasc_D000077408 | popularity_transfer_mesh | 24 | 2022-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1298 | y | known | - | 1.3 |
| trial_pasc_D000077408 | popularity_transfer_mesh | 36 | 2021-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1327 | y | known | - | 1.2 |
| trial_pasc_D000077408 | abc_transfer_mesh | 6 | 2024-01-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1159 | y | known | - | 3.6 |
| trial_pasc_D000077408 | abc_transfer_mesh | 12 | 2023-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1179 | y | known | - | 3.6 |
| trial_pasc_D000077408 | abc_transfer_mesh | 24 | 2022-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1214 | y | known | - | 3.1 |
| trial_pasc_D000077408 | abc_transfer_mesh | 36 | 2021-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1307 | y | known | - | 2.7 |
| trial_pasc_D000077408 | dwpc_transfer_mesh | 6 | 2024-01-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1259 | y | known | - | 3.0 |
| trial_pasc_D000077408 | dwpc_transfer_mesh | 12 | 2023-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1285 | y | known | - | 2.6 |
| trial_pasc_D000077408 | dwpc_transfer_mesh | 24 | 2022-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1326 | y | known | - | 2.4 |
| trial_pasc_D000077408 | dwpc_transfer_mesh | 36 | 2021-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1414 | y | known | - | 3.3 |
| trial_pasc_D000077408 | popularity_mesh | 6 | 2024-01-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1489 | y | known | - | 0.6 |
| trial_pasc_D000077408 | popularity_mesh | 12 | 2023-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1501 | y | known | - | 0.6 |
| trial_pasc_D000077408 | popularity_mesh | 24 | 2022-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1528 | y | known | - | 0.6 |
| trial_pasc_D000077408 | popularity_mesh | 36 | 2021-07-28 | 2024-07-31 | 2021-03-02 | 2024-07-31 | 1588 | y | known | - | 0.7 |
| trial_pasc_D009271 | popularity_transfer_mesh | 6 | 2020-07-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1279 | y | ranked | 56 | 1.3 |
| trial_pasc_D009271 | popularity_transfer_mesh | 12 | 2020-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1217 | y | ranked | 56 | 1.0 |
| trial_pasc_D009271 | popularity_transfer_mesh | 24 | 2019-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1194 | y | ranked | 67 | 1.0 |
| trial_pasc_D009271 | popularity_transfer_mesh | 36 | 2018-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1166 | y | ranked | 94 | 1.0 |
| trial_pasc_D009271 | abc_transfer_mesh | 6 | 2020-07-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1318 | y | ranked | 148 | 3.4 |
| trial_pasc_D009271 | abc_transfer_mesh | 12 | 2020-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1188 | y | ranked | 138 | 2.2 |
| trial_pasc_D009271 | abc_transfer_mesh | 24 | 2019-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1165 | y | ranked | 159 | 2.2 |
| trial_pasc_D009271 | abc_transfer_mesh | 36 | 2018-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1138 | y | ranked | 281 | 1.9 |
| trial_pasc_D009271 | dwpc_transfer_mesh | 6 | 2020-07-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1416 | y | ranked | 369 | 1.8 |
| trial_pasc_D009271 | dwpc_transfer_mesh | 12 | 2020-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1301 | y | ranked | 128 | 1.8 |
| trial_pasc_D009271 | dwpc_transfer_mesh | 24 | 2019-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1270 | y | ranked | 156 | 1.7 |
| trial_pasc_D009271 | dwpc_transfer_mesh | 36 | 2018-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1244 | y | ranked | 267 | 1.7 |
| trial_pasc_D009271 | popularity_mesh | 6 | 2020-07-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1593 | y | ranked | 137 | 0.7 |
| trial_pasc_D009271 | popularity_mesh | 12 | 2020-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1616 | y | ranked | 150 | 0.7 |
| trial_pasc_D009271 | popularity_mesh | 24 | 2019-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1597 | y | ranked | 156 | 0.7 |
| trial_pasc_D009271 | popularity_mesh | 36 | 2018-01-28 | 2021-01-28 | 2024-05-03 | 2021-01-28 | 1575 | y | ranked | 190 | 0.7 |
| trial_pasc_D001688 | popularity_transfer_mesh | 6 | 2020-09-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1302 | y | absent | - | 1.3 |
| trial_pasc_D001688 | popularity_transfer_mesh | 12 | 2020-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1225 | y | absent | - | 1.4 |
| trial_pasc_D001688 | popularity_transfer_mesh | 24 | 2019-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1201 | y | absent | - | 1.5 |
| trial_pasc_D001688 | popularity_transfer_mesh | 36 | 2018-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1172 | y | absent | - | 1.4 |
| trial_pasc_D001688 | abc_transfer_mesh | 6 | 2020-09-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1354 | y | absent | - | 4.7 |
| trial_pasc_D001688 | abc_transfer_mesh | 12 | 2020-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1213 | y | absent | - | 2.9 |
| trial_pasc_D001688 | abc_transfer_mesh | 24 | 2019-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1159 | y | absent | - | 2.4 |
| trial_pasc_D001688 | abc_transfer_mesh | 36 | 2018-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1142 | y | absent | - | 2.2 |
| trial_pasc_D001688 | dwpc_transfer_mesh | 6 | 2020-09-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1425 | y | absent | - | 2.5 |
| trial_pasc_D001688 | dwpc_transfer_mesh | 12 | 2020-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1329 | y | absent | - | 1.9 |
| trial_pasc_D001688 | dwpc_transfer_mesh | 24 | 2019-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1272 | y | absent | - | 2.0 |
| trial_pasc_D001688 | dwpc_transfer_mesh | 36 | 2018-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1251 | y | absent | - | 1.7 |
| trial_pasc_D001688 | popularity_mesh | 6 | 2020-09-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1573 | y | absent | - | 0.8 |
| trial_pasc_D001688 | popularity_mesh | 12 | 2020-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1616 | y | absent | - | 0.8 |
| trial_pasc_D001688 | popularity_mesh | 24 | 2019-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1597 | y | absent | - | 0.8 |
| trial_pasc_D001688 | popularity_mesh | 36 | 2018-03-26 | 2021-03-26 | 2021-10-02 | 2021-03-26 | 1575 | y | absent | - | 0.8 |
| trial_pasc_D020123 | popularity_transfer_mesh | 6 | 2021-01-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1327 | y | ranked | 279 | 1.4 |
| trial_pasc_D020123 | popularity_transfer_mesh | 12 | 2020-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1279 | y | ranked | 288 | 1.3 |
| trial_pasc_D020123 | popularity_transfer_mesh | 24 | 2019-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1208 | y | ranked | 384 | 1.2 |
| trial_pasc_D020123 | popularity_transfer_mesh | 36 | 2018-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1180 | y | ranked | 364 | 1.1 |
| trial_pasc_D020123 | abc_transfer_mesh | 6 | 2021-01-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1310 | y | ranked | 216 | 2.7 |
| trial_pasc_D020123 | abc_transfer_mesh | 12 | 2020-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1303 | y | ranked | 126 | 3.3 |
| trial_pasc_D020123 | abc_transfer_mesh | 24 | 2019-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1174 | y | ranked | 170 | 2.1 |
| trial_pasc_D020123 | abc_transfer_mesh | 36 | 2018-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1174 | y | ranked | 162 | 1.8 |
| trial_pasc_D020123 | dwpc_transfer_mesh | 6 | 2021-01-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1394 | y | ranked | 204 | 2.9 |
| trial_pasc_D020123 | dwpc_transfer_mesh | 12 | 2020-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1401 | y | ranked | 187 | 3.3 |
| trial_pasc_D020123 | dwpc_transfer_mesh | 24 | 2019-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1293 | y | ranked | 172 | 1.5 |
| trial_pasc_D020123 | dwpc_transfer_mesh | 36 | 2018-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1269 | y | ranked | 152 | 1.4 |
| trial_pasc_D020123 | popularity_mesh | 6 | 2021-01-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1646 | y | ranked | 131 | 0.6 |
| trial_pasc_D020123 | popularity_mesh | 12 | 2020-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1593 | y | ranked | 155 | 0.6 |
| trial_pasc_D020123 | popularity_mesh | 24 | 2019-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1597 | y | ranked | 161 | 0.6 |
| trial_pasc_D020123 | popularity_mesh | 36 | 2018-07-09 | 2021-07-09 | 2023-12-28 | 2021-07-09 | 1575 | y | ranked | 183 | 0.6 |
| trial_pasc_D015738 | popularity_transfer_mesh | 6 | 2021-06-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1325 | y | ranked | 108 | 1.2 |
| trial_pasc_D015738 | popularity_transfer_mesh | 12 | 2020-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1323 | y | ranked | 211 | 1.1 |
| trial_pasc_D015738 | popularity_transfer_mesh | 24 | 2019-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1215 | y | ranked | 820 | 1.1 |
| trial_pasc_D015738 | popularity_transfer_mesh | 36 | 2018-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1190 | y | ranked | 792 | 1.0 |
| trial_pasc_D015738 | abc_transfer_mesh | 6 | 2021-06-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1312 | y | ranked | 686 | 3.3 |
| trial_pasc_D015738 | abc_transfer_mesh | 12 | 2020-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1366 | y | ranked | 551 | 4.2 |
| trial_pasc_D015738 | abc_transfer_mesh | 24 | 2019-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1202 | y | ranked | 1025 | 1.8 |
| trial_pasc_D015738 | abc_transfer_mesh | 36 | 2018-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1185 | y | ranked | 984 | 1.9 |
| trial_pasc_D015738 | dwpc_transfer_mesh | 6 | 2021-06-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1411 | y | ranked | 807 | 3.2 |
| trial_pasc_D015738 | dwpc_transfer_mesh | 12 | 2020-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1458 | y | ranked | 108 | 3.6 |
| trial_pasc_D015738 | dwpc_transfer_mesh | 24 | 2019-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1311 | y | ranked | 1167 | 1.4 |
| trial_pasc_D015738 | dwpc_transfer_mesh | 36 | 2018-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1286 | y | ranked | 1137 | 1.4 |
| trial_pasc_D015738 | popularity_mesh | 6 | 2021-06-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1596 | y | ranked | 373 | 0.6 |
| trial_pasc_D015738 | popularity_mesh | 12 | 2020-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1554 | y | ranked | 1221 | 0.6 |
| trial_pasc_D015738 | popularity_mesh | 24 | 2019-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1597 | y | ranked | 1258 | 0.6 |
| trial_pasc_D015738 | popularity_mesh | 36 | 2018-12-28 | 2021-12-29 | 2023-06-26 | 2021-12-29 | 1575 | y | ranked | 1233 | 0.6 |
| trial_pasc_D000069059 | popularity_transfer_mesh | 6 | 2021-09-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1332 | y | ranked | 241 | 1.1 |
| trial_pasc_D000069059 | popularity_transfer_mesh | 12 | 2021-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1323 | y | ranked | 354 | 1.0 |
| trial_pasc_D000069059 | popularity_transfer_mesh | 24 | 2020-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1225 | y | ranked | 479 | 0.9 |
| trial_pasc_D000069059 | popularity_transfer_mesh | 36 | 2019-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1201 | y | ranked | 552 | 0.9 |
| trial_pasc_D000069059 | abc_transfer_mesh | 6 | 2021-09-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1296 | y | ranked | 236 | 2.8 |
| trial_pasc_D000069059 | abc_transfer_mesh | 12 | 2021-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1287 | y | ranked | 355 | 2.2 |
| trial_pasc_D000069059 | abc_transfer_mesh | 24 | 2020-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1202 | y | ranked | 279 | 2.1 |
| trial_pasc_D000069059 | abc_transfer_mesh | 36 | 2019-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1159 | y | ranked | 263 | 1.6 |
| trial_pasc_D000069059 | dwpc_transfer_mesh | 6 | 2021-09-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1412 | y | ranked | 417 | 3.0 |
| trial_pasc_D000069059 | dwpc_transfer_mesh | 12 | 2021-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1379 | y | ranked | 485 | 1.6 |
| trial_pasc_D000069059 | dwpc_transfer_mesh | 24 | 2020-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1321 | y | ranked | 466 | 1.3 |
| trial_pasc_D000069059 | dwpc_transfer_mesh | 36 | 2019-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1271 | y | ranked | 545 | 1.3 |
| trial_pasc_D000069059 | popularity_mesh | 6 | 2021-09-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1571 | y | ranked | 127 | 0.6 |
| trial_pasc_D000069059 | popularity_mesh | 12 | 2021-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1622 | y | ranked | 152 | 0.5 |
| trial_pasc_D000069059 | popularity_mesh | 24 | 2020-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1616 | y | ranked | 179 | 0.5 |
| trial_pasc_D000069059 | popularity_mesh | 36 | 2019-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1597 | y | ranked | 182 | 0.5 |
| trial_pasc_D000547 | popularity_transfer_mesh | 6 | 2022-06-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1299 | y | absent | - | 1.1 |
| trial_pasc_D000547 | popularity_transfer_mesh | 12 | 2021-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1319 | y | ranked | 63 | 1.1 |
| trial_pasc_D000547 | popularity_transfer_mesh | 24 | 2020-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1323 | y | ranked | 102 | 1.1 |
| trial_pasc_D000547 | popularity_transfer_mesh | 36 | 2019-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1215 | y | ranked | 185 | 0.8 |
| trial_pasc_D000547 | abc_transfer_mesh | 6 | 2022-06-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1209 | y | absent | - | 2.8 |
| trial_pasc_D000547 | abc_transfer_mesh | 12 | 2021-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1274 | y | ranked | 66 | 2.8 |
| trial_pasc_D000547 | abc_transfer_mesh | 24 | 2020-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1366 | y | ranked | 87 | 4.5 |
| trial_pasc_D000547 | abc_transfer_mesh | 36 | 2019-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1202 | y | ranked | 161 | 2.0 |
| trial_pasc_D000547 | dwpc_transfer_mesh | 6 | 2022-06-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1328 | y | absent | - | 3.3 |
| trial_pasc_D000547 | dwpc_transfer_mesh | 12 | 2021-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1387 | y | ranked | 129 | 1.9 |
| trial_pasc_D000547 | dwpc_transfer_mesh | 24 | 2020-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1458 | y | ranked | 331 | 1.8 |
| trial_pasc_D000547 | dwpc_transfer_mesh | 36 | 2019-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1311 | y | ranked | 382 | 1.3 |
| trial_pasc_D000547 | popularity_mesh | 6 | 2022-06-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1534 | y | absent | - | 0.6 |
| trial_pasc_D000547 | popularity_mesh | 12 | 2021-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1538 | y | ranked | 56 | 0.5 |
| trial_pasc_D000547 | popularity_mesh | 24 | 2020-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1554 | y | ranked | 86 | 0.5 |
| trial_pasc_D000547 | popularity_mesh | 36 | 2019-12-26 | 2022-12-26 | 2023-09-14 | 2022-12-26 | 1597 | y | ranked | 107 | 0.5 |
| trial_pasc_D016666 | popularity_transfer_mesh | 6 | 2022-11-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1281 | y | known | - | 1.2 |
| trial_pasc_D016666 | popularity_transfer_mesh | 12 | 2022-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1305 | y | known | - | 1.1 |
| trial_pasc_D016666 | popularity_transfer_mesh | 24 | 2021-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1319 | y | ranked | 251 | 1.0 |
| trial_pasc_D016666 | popularity_transfer_mesh | 36 | 2020-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1250 | y | ranked | 475 | 1.0 |
| trial_pasc_D016666 | abc_transfer_mesh | 6 | 2022-11-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1182 | y | known | - | 2.9 |
| trial_pasc_D016666 | abc_transfer_mesh | 12 | 2022-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1225 | y | known | - | 2.7 |
| trial_pasc_D016666 | abc_transfer_mesh | 24 | 2021-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1281 | y | ranked | 376 | 2.6 |
| trial_pasc_D016666 | abc_transfer_mesh | 36 | 2020-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1249 | y | ranked | 479 | 2.5 |
| trial_pasc_D016666 | dwpc_transfer_mesh | 6 | 2022-11-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1295 | y | known | - | 2.2 |
| trial_pasc_D016666 | dwpc_transfer_mesh | 12 | 2022-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1333 | y | known | - | 1.9 |
| trial_pasc_D016666 | dwpc_transfer_mesh | 24 | 2021-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1375 | y | ranked | 319 | 1.8 |
| trial_pasc_D016666 | dwpc_transfer_mesh | 36 | 2020-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1368 | y | ranked | 646 | 1.4 |
| trial_pasc_D016666 | popularity_mesh | 6 | 2022-11-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1481 | y | known | - | 0.6 |
| trial_pasc_D016666 | popularity_mesh | 12 | 2022-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1543 | y | known | - | 0.7 |
| trial_pasc_D016666 | popularity_mesh | 24 | 2021-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1597 | y | ranked | 604 | 0.6 |
| trial_pasc_D016666 | popularity_mesh | 36 | 2020-05-15 | 2023-05-15 | 2022-04-06 | 2023-05-15 | 1615 | y | ranked | 693 | 0.5 |
| trial_pasc_D000077483 | popularity_transfer_mesh | 6 | 2023-04-15 | 2023-10-15 | - | 2023-10-15 | 1279 | y | ranked | 181 | 1.3 |
| trial_pasc_D000077483 | popularity_transfer_mesh | 12 | 2022-10-15 | 2023-10-15 | - | 2023-10-15 | 1285 | y | ranked | 186 | 1.2 |
| trial_pasc_D000077483 | popularity_transfer_mesh | 24 | 2021-10-15 | 2023-10-15 | - | 2023-10-15 | 1322 | y | ranked | 275 | 1.1 |
| trial_pasc_D000077483 | popularity_transfer_mesh | 36 | 2020-10-15 | 2023-10-15 | - | 2023-10-15 | 1311 | y | ranked | 278 | 0.9 |
| trial_pasc_D000077483 | abc_transfer_mesh | 6 | 2023-04-15 | 2023-10-15 | - | 2023-10-15 | 1172 | y | ranked | 329 | 3.1 |
| trial_pasc_D000077483 | abc_transfer_mesh | 12 | 2022-10-15 | 2023-10-15 | - | 2023-10-15 | 1184 | y | ranked | 300 | 3.0 |
| trial_pasc_D000077483 | abc_transfer_mesh | 24 | 2021-10-15 | 2023-10-15 | - | 2023-10-15 | 1291 | y | ranked | 377 | 2.6 |
| trial_pasc_D000077483 | abc_transfer_mesh | 36 | 2020-10-15 | 2023-10-15 | - | 2023-10-15 | 1349 | y | ranked | 456 | 3.9 |
| trial_pasc_D000077483 | dwpc_transfer_mesh | 6 | 2023-04-15 | 2023-10-15 | - | 2023-10-15 | 1276 | y | ranked | 547 | 2.3 |
| trial_pasc_D000077483 | dwpc_transfer_mesh | 12 | 2022-10-15 | 2023-10-15 | - | 2023-10-15 | 1303 | y | ranked | 440 | 2.1 |
| trial_pasc_D000077483 | dwpc_transfer_mesh | 24 | 2021-10-15 | 2023-10-15 | - | 2023-10-15 | 1399 | y | ranked | 564 | 1.9 |
| trial_pasc_D000077483 | dwpc_transfer_mesh | 36 | 2020-10-15 | 2023-10-15 | - | 2023-10-15 | 1438 | y | ranked | 697 | 4.7 |
| trial_pasc_D000077483 | popularity_mesh | 6 | 2023-04-15 | 2023-10-15 | - | 2023-10-15 | 1519 | y | ranked | 200 | 0.6 |
| trial_pasc_D000077483 | popularity_mesh | 12 | 2022-10-15 | 2023-10-15 | - | 2023-10-15 | 1492 | y | ranked | 229 | 0.5 |
| trial_pasc_D000077483 | popularity_mesh | 24 | 2021-10-15 | 2023-10-15 | - | 2023-10-15 | 1556 | y | ranked | 286 | 0.5 |
| trial_pasc_D000077483 | popularity_mesh | 36 | 2020-10-15 | 2023-10-15 | - | 2023-10-15 | 1569 | y | ranked | 307 | 0.5 |
| trial_pasc_D008687 | popularity_transfer_mesh | 6 | 2023-04-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1279 | y | known | - | 1.2 |
| trial_pasc_D008687 | popularity_transfer_mesh | 12 | 2022-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1285 | y | known | - | 1.2 |
| trial_pasc_D008687 | popularity_transfer_mesh | 24 | 2021-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1322 | y | absent | - | 1.0 |
| trial_pasc_D008687 | popularity_transfer_mesh | 36 | 2020-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1311 | y | ranked | 110 | 0.9 |
| trial_pasc_D008687 | abc_transfer_mesh | 6 | 2023-04-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1172 | y | known | - | 3.0 |
| trial_pasc_D008687 | abc_transfer_mesh | 12 | 2022-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1184 | y | known | - | 3.5 |
| trial_pasc_D008687 | abc_transfer_mesh | 24 | 2021-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1291 | y | absent | - | 2.7 |
| trial_pasc_D008687 | abc_transfer_mesh | 36 | 2020-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1349 | y | ranked | 78 | 3.2 |
| trial_pasc_D008687 | dwpc_transfer_mesh | 6 | 2023-04-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1276 | y | known | - | 3.4 |
| trial_pasc_D008687 | dwpc_transfer_mesh | 12 | 2022-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1303 | y | known | - | 3.2 |
| trial_pasc_D008687 | dwpc_transfer_mesh | 24 | 2021-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1399 | y | absent | - | 3.0 |
| trial_pasc_D008687 | dwpc_transfer_mesh | 36 | 2020-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1438 | y | ranked | 48 | 3.5 |
| trial_pasc_D008687 | popularity_mesh | 6 | 2023-04-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1519 | y | known | - | 0.6 |
| trial_pasc_D008687 | popularity_mesh | 12 | 2022-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1492 | y | known | - | 0.6 |
| trial_pasc_D008687 | popularity_mesh | 24 | 2021-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1556 | y | absent | - | 0.5 |
| trial_pasc_D008687 | popularity_mesh | 36 | 2020-10-18 | 2023-10-18 | 2022-08-01 | 2023-10-18 | 1569 | y | ranked | 206 | 0.5 |
| trial_pasc_D000077592 | popularity_transfer_mesh | 6 | 2024-04-01 | 2024-10-01 | - | 2024-10-01 | 1241 | y | ranked | 242 | 1.3 |
| trial_pasc_D000077592 | popularity_transfer_mesh | 12 | 2023-10-01 | 2024-10-01 | - | 2024-10-01 | 1265 | y | ranked | 281 | 1.3 |
| trial_pasc_D000077592 | popularity_transfer_mesh | 24 | 2022-10-01 | 2024-10-01 | - | 2024-10-01 | 1285 | y | ranked | 292 | 1.2 |
| trial_pasc_D000077592 | popularity_transfer_mesh | 36 | 2021-10-01 | 2024-10-01 | - | 2024-10-01 | 1322 | y | ranked | 356 | 1.0 |
| trial_pasc_D000077592 | abc_transfer_mesh | 6 | 2024-04-01 | 2024-10-01 | - | 2024-10-01 | 1139 | y | ranked | 334 | 3.2 |
| trial_pasc_D000077592 | abc_transfer_mesh | 12 | 2023-10-01 | 2024-10-01 | - | 2024-10-01 | 1170 | y | ranked | 579 | 3.2 |
| trial_pasc_D000077592 | abc_transfer_mesh | 24 | 2022-10-01 | 2024-10-01 | - | 2024-10-01 | 1190 | y | ranked | 596 | 2.9 |
| trial_pasc_D000077592 | abc_transfer_mesh | 36 | 2021-10-01 | 2024-10-01 | - | 2024-10-01 | 1288 | y | ranked | 718 | 2.3 |
| trial_pasc_D000077592 | dwpc_transfer_mesh | 6 | 2024-04-01 | 2024-10-01 | - | 2024-10-01 | 1233 | y | ranked | 491 | 2.1 |
| trial_pasc_D000077592 | dwpc_transfer_mesh | 12 | 2023-10-01 | 2024-10-01 | - | 2024-10-01 | 1269 | y | ranked | 781 | 3.5 |
| trial_pasc_D000077592 | dwpc_transfer_mesh | 24 | 2022-10-01 | 2024-10-01 | - | 2024-10-01 | 1295 | y | ranked | 754 | 3.3 |
| trial_pasc_D000077592 | dwpc_transfer_mesh | 36 | 2021-10-01 | 2024-10-01 | - | 2024-10-01 | 1400 | y | ranked | 1044 | 2.9 |
| trial_pasc_D000077592 | popularity_mesh | 6 | 2024-04-01 | 2024-10-01 | - | 2024-10-01 | 1467 | y | ranked | 319 | 0.6 |
| trial_pasc_D000077592 | popularity_mesh | 12 | 2023-10-01 | 2024-10-01 | - | 2024-10-01 | 1480 | y | ranked | 327 | 0.6 |
| trial_pasc_D000077592 | popularity_mesh | 24 | 2022-10-01 | 2024-10-01 | - | 2024-10-01 | 1492 | y | ranked | 365 | 0.6 |
| trial_pasc_D000077592 | popularity_mesh | 36 | 2021-10-01 | 2024-10-01 | - | 2024-10-01 | 1556 | y | ranked | 437 | 0.5 |
| trial_pasc_D013654 | popularity_transfer_mesh | 6 | 2025-05-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1212 | y | absent | - | 1.3 |
| trial_pasc_D013654 | popularity_transfer_mesh | 12 | 2024-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1229 | y | absent | - | 1.4 |
| trial_pasc_D013654 | popularity_transfer_mesh | 24 | 2023-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1255 | y | absent | - | 1.2 |
| trial_pasc_D013654 | popularity_transfer_mesh | 36 | 2022-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1281 | y | absent | - | 1.2 |
| trial_pasc_D013654 | abc_transfer_mesh | 6 | 2025-05-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1131 | y | absent | - | 3.1 |
| trial_pasc_D013654 | abc_transfer_mesh | 12 | 2024-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1149 | y | absent | - | 3.0 |
| trial_pasc_D013654 | abc_transfer_mesh | 24 | 2023-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1167 | y | absent | - | 2.9 |
| trial_pasc_D013654 | abc_transfer_mesh | 36 | 2022-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1182 | y | absent | - | 2.7 |
| trial_pasc_D013654 | dwpc_transfer_mesh | 6 | 2025-05-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1227 | y | absent | - | 3.1 |
| trial_pasc_D013654 | dwpc_transfer_mesh | 12 | 2024-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1244 | y | absent | - | 2.4 |
| trial_pasc_D013654 | dwpc_transfer_mesh | 24 | 2023-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1262 | y | absent | - | 4.0 |
| trial_pasc_D013654 | dwpc_transfer_mesh | 36 | 2022-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1295 | y | absent | - | 3.1 |
| trial_pasc_D013654 | popularity_mesh | 6 | 2025-05-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1442 | y | absent | - | 0.6 |
| trial_pasc_D013654 | popularity_mesh | 12 | 2024-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1445 | y | absent | - | 0.6 |
| trial_pasc_D013654 | popularity_mesh | 24 | 2023-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1468 | y | absent | - | 0.7 |
| trial_pasc_D013654 | popularity_mesh | 36 | 2022-11-18 | 2025-11-18 | 2026-01-28 | 2025-11-18 | 1481 | y | absent | - | 0.5 |
| trial_pasc_D010889 | popularity_transfer_mesh | 6 | 2020-08-01 | 2021-02-01 | - | 2021-02-01 | 1285 | y | ranked | 380 | 0.9 |
| trial_pasc_D010889 | popularity_transfer_mesh | 12 | 2020-02-01 | 2021-02-01 | - | 2021-02-01 | 1224 | y | ranked | 345 | 0.7 |
| trial_pasc_D010889 | popularity_transfer_mesh | 24 | 2019-02-01 | 2021-02-01 | - | 2021-02-01 | 1200 | y | ranked | 317 | 0.7 |
| trial_pasc_D010889 | popularity_transfer_mesh | 36 | 2018-02-01 | 2021-02-01 | - | 2021-02-01 | 1168 | y | ranked | 296 | 0.7 |
| trial_pasc_D010889 | abc_transfer_mesh | 6 | 2020-08-01 | 2021-02-01 | - | 2021-02-01 | 1314 | y | ranked | 523 | 2.8 |
| trial_pasc_D010889 | abc_transfer_mesh | 12 | 2020-02-01 | 2021-02-01 | - | 2021-02-01 | 1187 | y | ranked | 381 | 2.1 |
| trial_pasc_D010889 | abc_transfer_mesh | 24 | 2019-02-01 | 2021-02-01 | - | 2021-02-01 | 1158 | y | ranked | 364 | 1.6 |
| trial_pasc_D010889 | abc_transfer_mesh | 36 | 2018-02-01 | 2021-02-01 | - | 2021-02-01 | 1139 | y | ranked | 399 | 1.4 |
| trial_pasc_D010889 | dwpc_transfer_mesh | 6 | 2020-08-01 | 2021-02-01 | - | 2021-02-01 | 1406 | y | ranked | 700 | 3.2 |
| trial_pasc_D010889 | dwpc_transfer_mesh | 12 | 2020-02-01 | 2021-02-01 | - | 2021-02-01 | 1306 | y | ranked | 416 | 2.2 |
| trial_pasc_D010889 | dwpc_transfer_mesh | 24 | 2019-02-01 | 2021-02-01 | - | 2021-02-01 | 1271 | y | ranked | 428 | 1.6 |
| trial_pasc_D010889 | dwpc_transfer_mesh | 36 | 2018-02-01 | 2021-02-01 | - | 2021-02-01 | 1244 | y | ranked | 454 | 1.2 |
| trial_pasc_D010889 | popularity_mesh | 6 | 2020-08-01 | 2021-02-01 | - | 2021-02-01 | 1576 | y | ranked | 286 | 0.5 |
| trial_pasc_D010889 | popularity_mesh | 12 | 2020-02-01 | 2021-02-01 | - | 2021-02-01 | 1616 | y | ranked | 312 | 0.5 |
| trial_pasc_D010889 | popularity_mesh | 24 | 2019-02-01 | 2021-02-01 | - | 2021-02-01 | 1597 | y | ranked | 303 | 0.5 |
| trial_pasc_D010889 | popularity_mesh | 36 | 2018-02-01 | 2021-02-01 | - | 2021-02-01 | 1575 | y | ranked | 297 | 0.5 |
| trial_pasc_D000090984 | popularity_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1318 | y | absent | - | 1.0 |
| trial_pasc_D000090984 | popularity_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1250 | y | absent | - | 0.9 |
| trial_pasc_D000090984 | popularity_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1204 | y | absent | - | 0.8 |
| trial_pasc_D000090984 | popularity_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1178 | y | absent | - | 0.8 |
| trial_pasc_D000090984 | abc_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1363 | y | absent | - | 3.8 |
| trial_pasc_D000090984 | abc_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1265 | y | absent | - | 2.5 |
| trial_pasc_D000090984 | abc_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1174 | y | absent | - | 1.6 |
| trial_pasc_D000090984 | abc_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1162 | y | absent | - | 1.9 |
| trial_pasc_D000090984 | dwpc_transfer_mesh | 6 | 2020-11-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1448 | y | absent | - | 4.6 |
| trial_pasc_D000090984 | dwpc_transfer_mesh | 12 | 2020-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1378 | y | absent | - | 2.8 |
| trial_pasc_D000090984 | dwpc_transfer_mesh | 24 | 2019-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1281 | y | absent | - | 1.3 |
| trial_pasc_D000090984 | dwpc_transfer_mesh | 36 | 2018-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1258 | y | absent | - | 1.3 |
| trial_pasc_D000090984 | popularity_mesh | 6 | 2020-11-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1562 | y | absent | - | 0.6 |
| trial_pasc_D000090984 | popularity_mesh | 12 | 2020-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1615 | y | absent | - | 0.6 |
| trial_pasc_D000090984 | popularity_mesh | 24 | 2019-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1597 | y | absent | - | 0.6 |
| trial_pasc_D000090984 | popularity_mesh | 36 | 2018-05-28 | 2021-05-28 | 2022-07-01 | 2021-05-28 | 1575 | y | absent | - | 0.6 |
| trial_pasc_D000090985 | popularity_transfer_mesh | 6 | 2021-05-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1319 | y | absent | - | 1.1 |
| trial_pasc_D000090985 | popularity_transfer_mesh | 12 | 2020-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1318 | y | absent | - | 1.0 |
| trial_pasc_D000090985 | popularity_transfer_mesh | 24 | 2019-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1215 | y | absent | - | 0.9 |
| trial_pasc_D000090985 | popularity_transfer_mesh | 36 | 2018-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1189 | y | absent | - | 0.9 |
| trial_pasc_D000090985 | abc_transfer_mesh | 6 | 2021-05-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1278 | y | absent | - | 2.5 |
| trial_pasc_D000090985 | abc_transfer_mesh | 12 | 2020-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1356 | y | absent | - | 3.9 |
| trial_pasc_D000090985 | abc_transfer_mesh | 24 | 2019-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1192 | y | absent | - | 2.1 |
| trial_pasc_D000090985 | abc_transfer_mesh | 36 | 2018-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1179 | y | absent | - | 1.7 |
| trial_pasc_D000090985 | dwpc_transfer_mesh | 6 | 2021-05-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1371 | y | absent | - | 3.0 |
| trial_pasc_D000090985 | dwpc_transfer_mesh | 12 | 2020-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1445 | y | absent | - | 3.4 |
| trial_pasc_D000090985 | dwpc_transfer_mesh | 24 | 2019-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1309 | y | absent | - | 1.4 |
| trial_pasc_D000090985 | dwpc_transfer_mesh | 36 | 2018-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1280 | y | absent | - | 1.4 |
| trial_pasc_D000090985 | popularity_mesh | 6 | 2021-05-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1597 | y | absent | - | 0.5 |
| trial_pasc_D000090985 | popularity_mesh | 12 | 2020-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1562 | y | absent | - | 0.5 |
| trial_pasc_D000090985 | popularity_mesh | 24 | 2019-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1597 | y | absent | - | 0.5 |
| trial_pasc_D000090985 | popularity_mesh | 36 | 2018-11-03 | 2021-11-03 | 2021-10-27 | 2021-11-03 | 1575 | y | absent | - | 0.5 |
| trial_pasc_D000068579 | popularity_transfer_mesh | 6 | 2021-06-28 | 2021-12-29 | - | 2021-12-29 | 1325 | y | ranked | 130 | 1.0 |
| trial_pasc_D000068579 | popularity_transfer_mesh | 12 | 2020-12-28 | 2021-12-29 | - | 2021-12-29 | 1323 | y | ranked | 151 | 0.9 |
| trial_pasc_D000068579 | popularity_transfer_mesh | 24 | 2019-12-28 | 2021-12-29 | - | 2021-12-29 | 1215 | y | ranked | 156 | 0.9 |
| trial_pasc_D000068579 | popularity_transfer_mesh | 36 | 2018-12-28 | 2021-12-29 | - | 2021-12-29 | 1190 | y | ranked | 146 | 0.8 |
| trial_pasc_D000068579 | abc_transfer_mesh | 6 | 2021-06-28 | 2021-12-29 | - | 2021-12-29 | 1312 | y | ranked | 114 | 2.3 |
| trial_pasc_D000068579 | abc_transfer_mesh | 12 | 2020-12-28 | 2021-12-29 | - | 2021-12-29 | 1366 | y | ranked | 135 | 3.6 |
| trial_pasc_D000068579 | abc_transfer_mesh | 24 | 2019-12-28 | 2021-12-29 | - | 2021-12-29 | 1202 | y | ranked | 103 | 1.5 |
| trial_pasc_D000068579 | abc_transfer_mesh | 36 | 2018-12-28 | 2021-12-29 | - | 2021-12-29 | 1185 | y | ranked | 103 | 1.6 |
| trial_pasc_D000068579 | dwpc_transfer_mesh | 6 | 2021-06-28 | 2021-12-29 | - | 2021-12-29 | 1411 | y | ranked | 80 | 2.7 |
| trial_pasc_D000068579 | dwpc_transfer_mesh | 12 | 2020-12-28 | 2021-12-29 | - | 2021-12-29 | 1458 | y | ranked | 341 | 2.3 |
| trial_pasc_D000068579 | dwpc_transfer_mesh | 24 | 2019-12-28 | 2021-12-29 | - | 2021-12-29 | 1311 | y | ranked | 87 | 1.4 |
| trial_pasc_D000068579 | dwpc_transfer_mesh | 36 | 2018-12-28 | 2021-12-29 | - | 2021-12-29 | 1286 | y | ranked | 71 | 1.3 |
| trial_pasc_D000068579 | popularity_mesh | 6 | 2021-06-28 | 2021-12-29 | - | 2021-12-29 | 1596 | y | ranked | 189 | 0.6 |
| trial_pasc_D000068579 | popularity_mesh | 12 | 2020-12-28 | 2021-12-29 | - | 2021-12-29 | 1554 | y | ranked | 195 | 0.7 |
| trial_pasc_D000068579 | popularity_mesh | 24 | 2019-12-28 | 2021-12-29 | - | 2021-12-29 | 1597 | y | ranked | 231 | 0.5 |
| trial_pasc_D000068579 | popularity_mesh | 36 | 2018-12-28 | 2021-12-29 | - | 2021-12-29 | 1575 | y | ranked | 221 | 0.6 |
| trial_pasc_D011239 | popularity_transfer_mesh | 6 | 2022-05-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1305 | y | known | - | 1.2 |
| trial_pasc_D011239 | popularity_transfer_mesh | 12 | 2021-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1328 | y | known | - | 1.1 |
| trial_pasc_D011239 | popularity_transfer_mesh | 24 | 2020-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1318 | y | known | - | 1.0 |
| trial_pasc_D011239 | popularity_transfer_mesh | 36 | 2019-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1215 | y | ranked | 34 | 0.9 |
| trial_pasc_D011239 | abc_transfer_mesh | 6 | 2022-05-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1234 | y | known | - | 2.8 |
| trial_pasc_D011239 | abc_transfer_mesh | 12 | 2021-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1288 | y | known | - | 3.0 |
| trial_pasc_D011239 | abc_transfer_mesh | 24 | 2020-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1357 | y | known | - | 3.7 |
| trial_pasc_D011239 | abc_transfer_mesh | 36 | 2019-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1191 | y | ranked | 50 | 1.7 |
| trial_pasc_D011239 | dwpc_transfer_mesh | 6 | 2022-05-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1331 | y | known | - | 3.2 |
| trial_pasc_D011239 | dwpc_transfer_mesh | 12 | 2021-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1393 | y | known | - | 1.8 |
| trial_pasc_D011239 | dwpc_transfer_mesh | 24 | 2020-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1447 | y | known | - | 1.6 |
| trial_pasc_D011239 | dwpc_transfer_mesh | 36 | 2019-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1309 | y | ranked | 65 | 1.4 |
| trial_pasc_D011239 | popularity_mesh | 6 | 2022-05-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1543 | y | known | - | 0.6 |
| trial_pasc_D011239 | popularity_mesh | 12 | 2021-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1549 | y | known | - | 0.7 |
| trial_pasc_D011239 | popularity_mesh | 24 | 2020-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1562 | y | known | - | 0.7 |
| trial_pasc_D011239 | popularity_mesh | 36 | 2019-11-11 | 2022-11-11 | 2020-10-13 | 2022-11-11 | 1597 | y | ranked | 41 | 0.6 |
| trial_pasc_D008094 | popularity_transfer_mesh | 6 | 2022-05-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1305 | y | absent | - | 1.3 |
| trial_pasc_D008094 | popularity_transfer_mesh | 12 | 2021-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1328 | y | absent | - | 1.2 |
| trial_pasc_D008094 | popularity_transfer_mesh | 24 | 2020-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1318 | y | absent | - | 1.0 |
| trial_pasc_D008094 | popularity_transfer_mesh | 36 | 2019-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1215 | y | absent | - | 0.8 |
| trial_pasc_D008094 | abc_transfer_mesh | 6 | 2022-05-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1220 | y | absent | - | 3.2 |
| trial_pasc_D008094 | abc_transfer_mesh | 12 | 2021-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1290 | y | absent | - | 2.7 |
| trial_pasc_D008094 | abc_transfer_mesh | 24 | 2020-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1363 | y | absent | - | 3.7 |
| trial_pasc_D008094 | abc_transfer_mesh | 36 | 2019-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1192 | y | absent | - | 1.6 |
| trial_pasc_D008094 | dwpc_transfer_mesh | 6 | 2022-05-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1333 | y | absent | - | 2.3 |
| trial_pasc_D008094 | dwpc_transfer_mesh | 12 | 2021-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1395 | y | absent | - | 1.9 |
| trial_pasc_D008094 | dwpc_transfer_mesh | 24 | 2020-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1448 | y | absent | - | 1.7 |
| trial_pasc_D008094 | dwpc_transfer_mesh | 36 | 2019-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1310 | y | absent | - | 1.4 |
| trial_pasc_D008094 | popularity_mesh | 6 | 2022-05-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1543 | y | absent | - | 0.6 |
| trial_pasc_D008094 | popularity_mesh | 12 | 2021-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1549 | y | absent | - | 0.6 |
| trial_pasc_D008094 | popularity_mesh | 24 | 2020-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1562 | y | absent | - | 0.6 |
| trial_pasc_D008094 | popularity_mesh | 36 | 2019-11-28 | 2022-11-28 | 2023-10-27 | 2022-11-28 | 1597 | y | absent | - | 0.5 |
| trial_pasc_D000077330 | popularity_transfer_mesh | 6 | 2023-01-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1284 | y | absent | - | 1.3 |
| trial_pasc_D000077330 | popularity_transfer_mesh | 12 | 2022-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1298 | y | absent | - | 1.3 |
| trial_pasc_D000077330 | popularity_transfer_mesh | 24 | 2021-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1327 | y | absent | - | 1.1 |
| trial_pasc_D000077330 | popularity_transfer_mesh | 36 | 2020-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1279 | y | absent | - | 1.0 |
| trial_pasc_D000077330 | abc_transfer_mesh | 6 | 2023-01-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1190 | y | absent | - | 3.1 |
| trial_pasc_D000077330 | abc_transfer_mesh | 12 | 2022-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1209 | y | absent | - | 2.8 |
| trial_pasc_D000077330 | abc_transfer_mesh | 24 | 2021-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1301 | y | absent | - | 2.4 |
| trial_pasc_D000077330 | abc_transfer_mesh | 36 | 2020-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1304 | y | absent | - | 2.8 |
| trial_pasc_D000077330 | dwpc_transfer_mesh | 6 | 2023-01-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1289 | y | absent | - | 2.5 |
| trial_pasc_D000077330 | dwpc_transfer_mesh | 12 | 2022-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1323 | y | absent | - | 2.0 |
| trial_pasc_D000077330 | dwpc_transfer_mesh | 24 | 2021-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1405 | y | absent | - | 1.8 |
| trial_pasc_D000077330 | dwpc_transfer_mesh | 36 | 2020-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1402 | y | absent | - | 1.7 |
| trial_pasc_D000077330 | popularity_mesh | 6 | 2023-01-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1537 | y | absent | - | 0.7 |
| trial_pasc_D000077330 | popularity_mesh | 12 | 2022-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1528 | y | absent | - | 0.6 |
| trial_pasc_D000077330 | popularity_mesh | 24 | 2021-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1588 | y | absent | - | 0.6 |
| trial_pasc_D000077330 | popularity_mesh | 36 | 2020-07-10 | 2023-07-10 | 2025-08-20 | 2023-07-10 | 1593 | y | absent | - | 0.5 |
| trial_pasc_D007136 | popularity_transfer_mesh | 6 | 2023-01-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1284 | y | known | - | 1.3 |
| trial_pasc_D007136 | popularity_transfer_mesh | 12 | 2022-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1298 | y | known | - | 1.2 |
| trial_pasc_D007136 | popularity_transfer_mesh | 24 | 2021-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1327 | y | known | - | 1.1 |
| trial_pasc_D007136 | popularity_transfer_mesh | 36 | 2020-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1279 | y | ranked | 24 | 1.0 |
| trial_pasc_D007136 | abc_transfer_mesh | 6 | 2023-01-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1190 | y | known | - | 3.4 |
| trial_pasc_D007136 | abc_transfer_mesh | 12 | 2022-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1209 | y | known | - | 3.0 |
| trial_pasc_D007136 | abc_transfer_mesh | 24 | 2021-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1301 | y | known | - | 2.7 |
| trial_pasc_D007136 | abc_transfer_mesh | 36 | 2020-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1304 | y | ranked | 16 | 3.0 |
| trial_pasc_D007136 | dwpc_transfer_mesh | 6 | 2023-01-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1289 | y | known | - | 2.1 |
| trial_pasc_D007136 | dwpc_transfer_mesh | 12 | 2022-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1323 | y | known | - | 2.1 |
| trial_pasc_D007136 | dwpc_transfer_mesh | 24 | 2021-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1405 | y | known | - | 1.9 |
| trial_pasc_D007136 | dwpc_transfer_mesh | 36 | 2020-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1402 | y | ranked | 77 | 1.7 |
| trial_pasc_D007136 | popularity_mesh | 6 | 2023-01-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1537 | y | known | - | 0.8 |
| trial_pasc_D007136 | popularity_mesh | 12 | 2022-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1528 | y | known | - | 0.7 |
| trial_pasc_D007136 | popularity_mesh | 24 | 2021-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1588 | y | known | - | 0.6 |
| trial_pasc_D007136 | popularity_mesh | 36 | 2020-07-10 | 2023-07-10 | 2021-03-01 | 2023-07-10 | 1593 | y | ranked | 14 | 0.6 |
| trial_pasc_D017332 | popularity_transfer_mesh | 6 | 2023-09-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1267 | y | known | - | 1.4 |
| trial_pasc_D017332 | popularity_transfer_mesh | 12 | 2023-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1277 | y | known | - | 1.4 |
| trial_pasc_D017332 | popularity_transfer_mesh | 24 | 2022-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1315 | y | known | - | 1.2 |
| trial_pasc_D017332 | popularity_transfer_mesh | 36 | 2021-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1323 | y | ranked | 496 | 1.1 |
| trial_pasc_D017332 | abc_transfer_mesh | 6 | 2023-09-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1173 | y | known | - | 3.9 |
| trial_pasc_D017332 | abc_transfer_mesh | 12 | 2023-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1174 | y | known | - | 3.1 |
| trial_pasc_D017332 | abc_transfer_mesh | 24 | 2022-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1236 | y | known | - | 2.8 |
| trial_pasc_D017332 | abc_transfer_mesh | 36 | 2021-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1287 | y | ranked | 935 | 2.4 |
| trial_pasc_D017332 | dwpc_transfer_mesh | 6 | 2023-09-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1274 | y | known | - | 2.2 |
| trial_pasc_D017332 | dwpc_transfer_mesh | 12 | 2023-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1280 | y | known | - | 2.2 |
| trial_pasc_D017332 | dwpc_transfer_mesh | 24 | 2022-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1339 | y | known | - | 2.1 |
| trial_pasc_D017332 | dwpc_transfer_mesh | 36 | 2021-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1379 | y | ranked | 788 | 2.9 |
| trial_pasc_D017332 | popularity_mesh | 6 | 2023-09-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1485 | y | known | - | 0.6 |
| trial_pasc_D017332 | popularity_mesh | 12 | 2023-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1522 | y | known | - | 0.6 |
| trial_pasc_D017332 | popularity_mesh | 24 | 2022-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1561 | y | known | - | 0.7 |
| trial_pasc_D017332 | popularity_mesh | 36 | 2021-03-08 | 2024-03-08 | 2021-12-15 | 2024-03-08 | 1622 | y | ranked | 653 | 0.6 |
| trial_pasc_D008550 | popularity_transfer_mesh | 6 | 2024-01-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1255 | y | known | - | 1.7 |
| trial_pasc_D008550 | popularity_transfer_mesh | 12 | 2023-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1277 | y | known | - | 1.3 |
| trial_pasc_D008550 | popularity_transfer_mesh | 24 | 2022-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1298 | y | known | - | 1.3 |
| trial_pasc_D008550 | popularity_transfer_mesh | 36 | 2021-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1327 | y | ranked | 9 | 1.3 |
| trial_pasc_D008550 | abc_transfer_mesh | 6 | 2024-01-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1159 | y | known | - | 3.7 |
| trial_pasc_D008550 | abc_transfer_mesh | 12 | 2023-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1179 | y | known | - | 3.3 |
| trial_pasc_D008550 | abc_transfer_mesh | 24 | 2022-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1214 | y | known | - | 3.0 |
| trial_pasc_D008550 | abc_transfer_mesh | 36 | 2021-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1307 | y | ranked | 7 | 2.8 |
| trial_pasc_D008550 | dwpc_transfer_mesh | 6 | 2024-01-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1259 | y | known | - | 4.1 |
| trial_pasc_D008550 | dwpc_transfer_mesh | 12 | 2023-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1285 | y | known | - | 4.0 |
| trial_pasc_D008550 | dwpc_transfer_mesh | 24 | 2022-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1326 | y | known | - | 3.7 |
| trial_pasc_D008550 | dwpc_transfer_mesh | 36 | 2021-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1414 | y | ranked | 3 | 3.0 |
| trial_pasc_D008550 | popularity_mesh | 6 | 2024-01-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1489 | y | known | - | 0.6 |
| trial_pasc_D008550 | popularity_mesh | 12 | 2023-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1501 | y | known | - | 0.6 |
| trial_pasc_D008550 | popularity_mesh | 24 | 2022-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1528 | y | known | - | 0.6 |
| trial_pasc_D008550 | popularity_mesh | 36 | 2021-07-28 | 2024-07-31 | 2022-07-23 | 2024-07-31 | 1588 | y | ranked | 22 | 0.7 |
| trial_pasc_D009243 | popularity_transfer_mesh | 6 | 2020-07-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1279 | y | absent | - | 1.0 |
| trial_pasc_D009243 | popularity_transfer_mesh | 12 | 2020-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1217 | y | absent | - | 0.9 |
| trial_pasc_D009243 | popularity_transfer_mesh | 24 | 2019-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1194 | y | absent | - | 0.8 |
| trial_pasc_D009243 | popularity_transfer_mesh | 36 | 2018-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1166 | y | absent | - | 0.8 |
| trial_pasc_D009243 | abc_transfer_mesh | 6 | 2020-07-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1318 | y | absent | - | 3.0 |
| trial_pasc_D009243 | abc_transfer_mesh | 12 | 2020-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1188 | y | absent | - | 2.0 |
| trial_pasc_D009243 | abc_transfer_mesh | 24 | 2019-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1165 | y | absent | - | 1.9 |
| trial_pasc_D009243 | abc_transfer_mesh | 36 | 2018-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1138 | y | absent | - | 1.7 |
| trial_pasc_D009243 | dwpc_transfer_mesh | 6 | 2020-07-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1416 | y | absent | - | 1.7 |
| trial_pasc_D009243 | dwpc_transfer_mesh | 12 | 2020-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1301 | y | absent | - | 1.4 |
| trial_pasc_D009243 | dwpc_transfer_mesh | 24 | 2019-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1270 | y | absent | - | 1.4 |
| trial_pasc_D009243 | dwpc_transfer_mesh | 36 | 2018-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1244 | y | absent | - | 1.4 |
| trial_pasc_D009243 | popularity_mesh | 6 | 2020-07-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1593 | y | absent | - | 0.7 |
| trial_pasc_D009243 | popularity_mesh | 12 | 2020-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1616 | y | absent | - | 0.6 |
| trial_pasc_D009243 | popularity_mesh | 24 | 2019-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1597 | y | absent | - | 0.6 |
| trial_pasc_D009243 | popularity_mesh | 36 | 2018-01-28 | 2021-01-28 | 2022-04-13 | 2021-01-28 | 1575 | y | absent | - | 0.6 |
| trial_pasc_D011206 | popularity_transfer_mesh | 6 | 2020-10-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1311 | y | ranked | 125 | 1.0 |
| trial_pasc_D011206 | popularity_transfer_mesh | 12 | 2020-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1227 | y | ranked | 696 | 0.9 |
| trial_pasc_D011206 | popularity_transfer_mesh | 24 | 2019-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1201 | y | ranked | 667 | 0.9 |
| trial_pasc_D011206 | popularity_transfer_mesh | 36 | 2018-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1174 | y | ranked | 649 | 0.9 |
| trial_pasc_D011206 | abc_transfer_mesh | 6 | 2020-10-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1342 | y | ranked | 206 | 3.9 |
| trial_pasc_D011206 | abc_transfer_mesh | 12 | 2020-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1211 | y | ranked | 751 | 2.3 |
| trial_pasc_D011206 | abc_transfer_mesh | 24 | 2019-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1159 | y | ranked | 883 | 1.7 |
| trial_pasc_D011206 | abc_transfer_mesh | 36 | 2018-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1142 | y | ranked | 860 | 1.7 |
| trial_pasc_D011206 | dwpc_transfer_mesh | 6 | 2020-10-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1424 | y | ranked | 52 | 3.6 |
| trial_pasc_D011206 | dwpc_transfer_mesh | 12 | 2020-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1340 | y | ranked | 860 | 1.7 |
| trial_pasc_D011206 | dwpc_transfer_mesh | 24 | 2019-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1271 | y | ranked | 1138 | 1.3 |
| trial_pasc_D011206 | dwpc_transfer_mesh | 36 | 2018-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1247 | y | ranked | 1104 | 1.3 |
| trial_pasc_D011206 | popularity_mesh | 6 | 2020-10-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1569 | y | ranked | 767 | 0.6 |
| trial_pasc_D011206 | popularity_mesh | 12 | 2020-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1615 | y | ranked | 811 | 0.6 |
| trial_pasc_D011206 | popularity_mesh | 24 | 2019-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1597 | y | ranked | 783 | 0.6 |
| trial_pasc_D011206 | popularity_mesh | 36 | 2018-04-01 | 2021-04-01 | 2022-10-01 | 2021-04-01 | 1575 | y | ranked | 746 | 0.6 |
| trial_pasc_D012964 | popularity_transfer_mesh | 6 | 2020-10-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1311 | y | absent | - | 1.0 |
| trial_pasc_D012964 | popularity_transfer_mesh | 12 | 2020-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1227 | y | absent | - | 0.9 |
| trial_pasc_D012964 | popularity_transfer_mesh | 24 | 2019-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1201 | y | absent | - | 1.0 |
| trial_pasc_D012964 | popularity_transfer_mesh | 36 | 2018-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1174 | y | absent | - | 0.9 |
| trial_pasc_D012964 | abc_transfer_mesh | 6 | 2020-10-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1356 | y | absent | - | 3.7 |
| trial_pasc_D012964 | abc_transfer_mesh | 12 | 2020-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1235 | y | absent | - | 2.4 |
| trial_pasc_D012964 | abc_transfer_mesh | 24 | 2019-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1173 | y | absent | - | 1.7 |
| trial_pasc_D012964 | abc_transfer_mesh | 36 | 2018-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1143 | y | absent | - | 1.7 |
| trial_pasc_D012964 | dwpc_transfer_mesh | 6 | 2020-10-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1440 | y | absent | - | 4.3 |
| trial_pasc_D012964 | dwpc_transfer_mesh | 12 | 2020-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1361 | y | absent | - | 2.8 |
| trial_pasc_D012964 | dwpc_transfer_mesh | 24 | 2019-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1276 | y | absent | - | 1.5 |
| trial_pasc_D012964 | dwpc_transfer_mesh | 36 | 2018-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1249 | y | absent | - | 1.4 |
| trial_pasc_D012964 | popularity_mesh | 6 | 2020-10-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1569 | y | absent | - | 0.6 |
| trial_pasc_D012964 | popularity_mesh | 12 | 2020-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1615 | y | absent | - | 0.6 |
| trial_pasc_D012964 | popularity_mesh | 24 | 2019-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1597 | y | absent | - | 0.6 |
| trial_pasc_D012964 | popularity_mesh | 36 | 2018-04-27 | 2021-04-27 | 2021-07-22 | 2021-04-27 | 1575 | y | absent | - | 0.6 |
| trial_pasc_D014612 | popularity_transfer_mesh | 6 | 2020-11-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1318 | y | absent | - | 1.0 |
| trial_pasc_D014612 | popularity_transfer_mesh | 12 | 2020-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1250 | y | ranked | 44 | 0.9 |
| trial_pasc_D014612 | popularity_transfer_mesh | 24 | 2019-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1204 | y | ranked | 55 | 0.9 |
| trial_pasc_D014612 | popularity_transfer_mesh | 36 | 2018-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1178 | y | ranked | 59 | 0.9 |
| trial_pasc_D014612 | abc_transfer_mesh | 6 | 2020-11-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1356 | y | absent | - | 3.8 |
| trial_pasc_D014612 | abc_transfer_mesh | 12 | 2020-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1237 | y | ranked | 27 | 2.5 |
| trial_pasc_D014612 | abc_transfer_mesh | 24 | 2019-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1173 | y | ranked | 33 | 1.7 |
| trial_pasc_D014612 | abc_transfer_mesh | 36 | 2018-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1154 | y | ranked | 39 | 1.8 |
| trial_pasc_D014612 | dwpc_transfer_mesh | 6 | 2020-11-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1445 | y | absent | - | 4.4 |
| trial_pasc_D014612 | dwpc_transfer_mesh | 12 | 2020-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1364 | y | ranked | 23 | 2.4 |
| trial_pasc_D014612 | dwpc_transfer_mesh | 24 | 2019-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1278 | y | ranked | 59 | 1.3 |
| trial_pasc_D014612 | dwpc_transfer_mesh | 36 | 2018-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1252 | y | ranked | 76 | 1.3 |
| trial_pasc_D014612 | popularity_mesh | 6 | 2020-11-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1562 | y | absent | - | 0.6 |
| trial_pasc_D014612 | popularity_mesh | 12 | 2020-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1615 | y | ranked | 39 | 0.7 |
| trial_pasc_D014612 | popularity_mesh | 24 | 2019-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1597 | y | ranked | 39 | 0.6 |
| trial_pasc_D014612 | popularity_mesh | 36 | 2018-05-04 | 2021-05-04 | 2021-04-08 | 2021-05-04 | 1575 | y | ranked | 39 | 0.6 |
| trial_pasc_D012965 | popularity_transfer_mesh | 6 | 2020-12-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1323 | y | absent | - | 1.0 |
| trial_pasc_D012965 | popularity_transfer_mesh | 12 | 2020-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1265 | y | absent | - | 0.9 |
| trial_pasc_D012965 | popularity_transfer_mesh | 24 | 2019-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1205 | y | absent | - | 0.9 |
| trial_pasc_D012965 | popularity_transfer_mesh | 36 | 2018-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1179 | y | absent | - | 0.9 |
| trial_pasc_D012965 | abc_transfer_mesh | 6 | 2020-12-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1366 | y | absent | - | 3.7 |
| trial_pasc_D012965 | abc_transfer_mesh | 12 | 2020-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1289 | y | absent | - | 2.8 |
| trial_pasc_D012965 | abc_transfer_mesh | 24 | 2019-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1178 | y | absent | - | 1.6 |
| trial_pasc_D012965 | abc_transfer_mesh | 36 | 2018-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1163 | y | absent | - | 1.6 |
| trial_pasc_D012965 | dwpc_transfer_mesh | 6 | 2020-12-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1458 | y | absent | - | 4.6 |
| trial_pasc_D012965 | dwpc_transfer_mesh | 12 | 2020-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1384 | y | absent | - | 2.5 |
| trial_pasc_D012965 | dwpc_transfer_mesh | 24 | 2019-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1288 | y | absent | - | 1.3 |
| trial_pasc_D012965 | dwpc_transfer_mesh | 36 | 2018-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1259 | y | absent | - | 1.3 |
| trial_pasc_D012965 | popularity_mesh | 6 | 2020-12-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1554 | y | absent | - | 0.6 |
| trial_pasc_D012965 | popularity_mesh | 12 | 2020-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1603 | y | absent | - | 0.6 |
| trial_pasc_D012965 | popularity_mesh | 24 | 2019-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1597 | y | absent | - | 0.5 |
| trial_pasc_D012965 | popularity_mesh | 36 | 2018-06-25 | 2021-06-25 | 2022-10-19 | 2021-06-25 | 1575 | y | absent | - | 0.5 |
| trial_pasc_D000078784 | popularity_transfer_mesh | 6 | 2021-03-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1323 | y | ranked | 645 | 1.0 |
| trial_pasc_D000078784 | popularity_transfer_mesh | 12 | 2020-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1302 | y | ranked | 744 | 1.1 |
| trial_pasc_D000078784 | popularity_transfer_mesh | 24 | 2019-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1211 | y | ranked | 650 | 0.9 |
| trial_pasc_D000078784 | popularity_transfer_mesh | 36 | 2018-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1183 | y | ranked | 628 | 0.8 |
| trial_pasc_D000078784 | abc_transfer_mesh | 6 | 2021-03-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1293 | y | ranked | 541 | 2.2 |
| trial_pasc_D000078784 | abc_transfer_mesh | 12 | 2020-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1346 | y | ranked | 774 | 3.2 |
| trial_pasc_D000078784 | abc_transfer_mesh | 24 | 2019-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1192 | y | ranked | 556 | 1.6 |
| trial_pasc_D000078784 | abc_transfer_mesh | 36 | 2018-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1181 | y | ranked | 532 | 1.7 |
| trial_pasc_D000078784 | dwpc_transfer_mesh | 6 | 2021-03-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1382 | y | ranked | 405 | 2.9 |
| trial_pasc_D000078784 | dwpc_transfer_mesh | 12 | 2020-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1425 | y | ranked | 738 | 3.3 |
| trial_pasc_D000078784 | dwpc_transfer_mesh | 24 | 2019-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1306 | y | ranked | 450 | 1.4 |
| trial_pasc_D000078784 | dwpc_transfer_mesh | 36 | 2018-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1278 | y | ranked | 451 | 1.4 |
| trial_pasc_D000078784 | popularity_mesh | 6 | 2021-03-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1622 | y | ranked | 1015 | 0.5 |
| trial_pasc_D000078784 | popularity_mesh | 12 | 2020-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1573 | y | ranked | 1157 | 0.6 |
| trial_pasc_D000078784 | popularity_mesh | 24 | 2019-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1597 | y | ranked | 1172 | 0.5 |
| trial_pasc_D000078784 | popularity_mesh | 36 | 2018-09-16 | 2021-09-16 | 2024-03-01 | 2021-09-16 | 1575 | y | ranked | 1149 | 0.5 |
| trial_pasc_D003474 | popularity_transfer_mesh | 6 | 2021-07-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1327 | y | absent | - | 1.1 |
| trial_pasc_D003474 | popularity_transfer_mesh | 12 | 2021-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1327 | y | ranked | 92 | 1.0 |
| trial_pasc_D003474 | popularity_transfer_mesh | 24 | 2020-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1217 | y | ranked | 218 | 0.9 |
| trial_pasc_D003474 | popularity_transfer_mesh | 36 | 2019-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1194 | y | ranked | 204 | 0.9 |
| trial_pasc_D003474 | abc_transfer_mesh | 6 | 2021-07-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1304 | y | absent | - | 2.8 |
| trial_pasc_D003474 | abc_transfer_mesh | 12 | 2021-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1313 | y | ranked | 49 | 2.3 |
| trial_pasc_D003474 | abc_transfer_mesh | 24 | 2020-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1188 | y | ranked | 102 | 1.8 |
| trial_pasc_D003474 | abc_transfer_mesh | 36 | 2019-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1165 | y | ranked | 94 | 1.7 |
| trial_pasc_D003474 | dwpc_transfer_mesh | 6 | 2021-07-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1411 | y | absent | - | 3.7 |
| trial_pasc_D003474 | dwpc_transfer_mesh | 12 | 2021-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1398 | y | ranked | 29 | 2.0 |
| trial_pasc_D003474 | dwpc_transfer_mesh | 24 | 2020-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1301 | y | ranked | 98 | 1.6 |
| trial_pasc_D003474 | dwpc_transfer_mesh | 36 | 2019-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1270 | y | ranked | 89 | 1.4 |
| trial_pasc_D003474 | popularity_mesh | 6 | 2021-07-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1588 | y | absent | - | 0.6 |
| trial_pasc_D003474 | popularity_mesh | 12 | 2021-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1646 | y | ranked | 142 | 0.6 |
| trial_pasc_D003474 | popularity_mesh | 24 | 2020-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1616 | y | ranked | 247 | 0.6 |
| trial_pasc_D003474 | popularity_mesh | 36 | 2019-01-17 | 2022-01-17 | 2022-01-07 | 2022-01-17 | 1597 | y | ranked | 243 | 0.6 |
| trial_pasc_D015636 | popularity_transfer_mesh | 6 | 2021-07-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1327 | y | absent | - | 1.3 |
| trial_pasc_D015636 | popularity_transfer_mesh | 12 | 2021-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1327 | y | absent | - | 1.1 |
| trial_pasc_D015636 | popularity_transfer_mesh | 24 | 2020-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1217 | y | absent | - | 1.0 |
| trial_pasc_D015636 | popularity_transfer_mesh | 36 | 2019-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1194 | y | absent | - | 1.0 |
| trial_pasc_D015636 | abc_transfer_mesh | 6 | 2021-07-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1307 | y | absent | - | 2.8 |
| trial_pasc_D015636 | abc_transfer_mesh | 12 | 2021-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1315 | y | absent | - | 2.4 |
| trial_pasc_D015636 | abc_transfer_mesh | 24 | 2020-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1188 | y | absent | - | 2.1 |
| trial_pasc_D015636 | abc_transfer_mesh | 36 | 2019-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1165 | y | absent | - | 1.9 |
| trial_pasc_D015636 | dwpc_transfer_mesh | 6 | 2021-07-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1414 | y | absent | - | 3.5 |
| trial_pasc_D015636 | dwpc_transfer_mesh | 12 | 2021-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1401 | y | absent | - | 2.0 |
| trial_pasc_D015636 | dwpc_transfer_mesh | 24 | 2020-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1301 | y | absent | - | 1.6 |
| trial_pasc_D015636 | dwpc_transfer_mesh | 36 | 2019-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1270 | y | absent | - | 1.5 |
| trial_pasc_D015636 | popularity_mesh | 6 | 2021-07-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1588 | y | absent | - | 0.6 |
| trial_pasc_D015636 | popularity_mesh | 12 | 2021-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1646 | y | absent | - | 0.6 |
| trial_pasc_D015636 | popularity_mesh | 24 | 2020-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1616 | y | absent | - | 0.6 |
| trial_pasc_D015636 | popularity_mesh | 36 | 2019-01-28 | 2022-01-30 | 2024-01-01 | 2022-01-30 | 1597 | y | absent | - | 0.6 |
| trial_pasc_D000068877 | popularity_transfer_mesh | 6 | 2021-08-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1328 | y | ranked | 107 | 1.3 |
| trial_pasc_D000068877 | popularity_transfer_mesh | 12 | 2021-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1326 | y | ranked | 151 | 1.3 |
| trial_pasc_D000068877 | popularity_transfer_mesh | 24 | 2020-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1224 | y | ranked | 423 | 1.1 |
| trial_pasc_D000068877 | popularity_transfer_mesh | 36 | 2019-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1200 | y | ranked | 399 | 0.9 |
| trial_pasc_D000068877 | abc_transfer_mesh | 6 | 2021-08-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1299 | y | ranked | 165 | 2.8 |
| trial_pasc_D000068877 | abc_transfer_mesh | 12 | 2021-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1297 | y | ranked | 206 | 2.7 |
| trial_pasc_D000068877 | abc_transfer_mesh | 24 | 2020-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1191 | y | ranked | 371 | 2.3 |
| trial_pasc_D000068877 | abc_transfer_mesh | 36 | 2019-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1158 | y | ranked | 352 | 2.0 |
| trial_pasc_D000068877 | dwpc_transfer_mesh | 6 | 2021-08-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1406 | y | ranked | 290 | 3.5 |
| trial_pasc_D000068877 | dwpc_transfer_mesh | 12 | 2021-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1384 | y | ranked | 276 | 2.0 |
| trial_pasc_D000068877 | dwpc_transfer_mesh | 24 | 2020-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1308 | y | ranked | 535 | 1.5 |
| trial_pasc_D000068877 | dwpc_transfer_mesh | 36 | 2019-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1271 | y | ranked | 467 | 1.5 |
| trial_pasc_D000068877 | popularity_mesh | 6 | 2021-08-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1580 | y | ranked | 158 | 0.7 |
| trial_pasc_D000068877 | popularity_mesh | 12 | 2021-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1633 | y | ranked | 186 | 0.6 |
| trial_pasc_D000068877 | popularity_mesh | 24 | 2020-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1616 | y | ranked | 355 | 0.6 |
| trial_pasc_D000068877 | popularity_mesh | 36 | 2019-02-06 | 2022-02-06 | 2023-08-02 | 2022-02-06 | 1597 | y | ranked | 338 | 0.6 |
| trial_pasc_D000069285 | popularity_transfer_mesh | 6 | 2021-08-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1328 | y | absent | - | 1.2 |
| trial_pasc_D000069285 | popularity_transfer_mesh | 12 | 2021-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1326 | y | ranked | 59 | 1.5 |
| trial_pasc_D000069285 | popularity_transfer_mesh | 24 | 2020-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1224 | y | ranked | 89 | 0.9 |
| trial_pasc_D000069285 | popularity_transfer_mesh | 36 | 2019-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1200 | y | ranked | 89 | 1.0 |
| trial_pasc_D000069285 | abc_transfer_mesh | 6 | 2021-08-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1299 | y | absent | - | 1.4 |
| trial_pasc_D000069285 | abc_transfer_mesh | 12 | 2021-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1297 | y | ranked | 113 | 1.4 |
| trial_pasc_D000069285 | abc_transfer_mesh | 24 | 2020-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1191 | y | ranked | 233 | 1.1 |
| trial_pasc_D000069285 | abc_transfer_mesh | 36 | 2019-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1158 | y | ranked | 212 | 1.1 |
| trial_pasc_D000069285 | dwpc_transfer_mesh | 6 | 2021-08-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1406 | y | absent | - | 1.6 |
| trial_pasc_D000069285 | dwpc_transfer_mesh | 12 | 2021-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1384 | y | ranked | 159 | 1.5 |
| trial_pasc_D000069285 | dwpc_transfer_mesh | 24 | 2020-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1308 | y | ranked | 422 | 1.3 |
| trial_pasc_D000069285 | dwpc_transfer_mesh | 36 | 2019-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1271 | y | ranked | 463 | 1.3 |
| trial_pasc_D000069285 | popularity_mesh | 6 | 2021-08-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1580 | y | absent | - | 0.6 |
| trial_pasc_D000069285 | popularity_mesh | 12 | 2021-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1633 | y | ranked | 85 | 0.7 |
| trial_pasc_D000069285 | popularity_mesh | 24 | 2020-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1616 | y | ranked | 123 | 0.6 |
| trial_pasc_D000069285 | popularity_mesh | 36 | 2019-02-06 | 2022-02-06 | 2022-09-09 | 2022-02-06 | 1597 | y | ranked | 121 | 0.6 |
| trial_pasc_D011562 | popularity_transfer_mesh | 6 | 2021-09-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1332 | y | absent | - | 1.3 |
| trial_pasc_D011562 | popularity_transfer_mesh | 12 | 2021-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1323 | y | absent | - | 1.4 |
| trial_pasc_D011562 | popularity_transfer_mesh | 24 | 2020-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1225 | y | absent | - | 1.0 |
| trial_pasc_D011562 | popularity_transfer_mesh | 36 | 2019-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1201 | y | absent | - | 1.0 |
| trial_pasc_D011562 | abc_transfer_mesh | 6 | 2021-09-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1297 | y | absent | - | 3.0 |
| trial_pasc_D011562 | abc_transfer_mesh | 12 | 2021-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1285 | y | absent | - | 2.5 |
| trial_pasc_D011562 | abc_transfer_mesh | 24 | 2020-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1201 | y | absent | - | 2.4 |
| trial_pasc_D011562 | abc_transfer_mesh | 36 | 2019-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1158 | y | absent | - | 1.8 |
| trial_pasc_D011562 | dwpc_transfer_mesh | 6 | 2021-09-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1410 | y | absent | - | 4.0 |
| trial_pasc_D011562 | dwpc_transfer_mesh | 12 | 2021-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1377 | y | absent | - | 1.9 |
| trial_pasc_D011562 | dwpc_transfer_mesh | 24 | 2020-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1319 | y | absent | - | 1.5 |
| trial_pasc_D011562 | dwpc_transfer_mesh | 36 | 2019-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1269 | y | absent | - | 1.4 |
| trial_pasc_D011562 | popularity_mesh | 6 | 2021-09-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1571 | y | absent | - | 0.6 |
| trial_pasc_D011562 | popularity_mesh | 12 | 2021-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1622 | y | absent | - | 0.6 |
| trial_pasc_D011562 | popularity_mesh | 24 | 2020-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1616 | y | absent | - | 0.6 |
| trial_pasc_D011562 | popularity_mesh | 36 | 2019-03-03 | 2022-03-03 | 2023-08-31 | 2022-03-03 | 1597 | y | absent | - | 0.6 |
| trial_pasc_D008790 | popularity_transfer_mesh | 6 | 2021-09-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1332 | y | ranked | 250 | 1.3 |
| trial_pasc_D008790 | popularity_transfer_mesh | 12 | 2021-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1323 | y | ranked | 263 | 1.2 |
| trial_pasc_D008790 | popularity_transfer_mesh | 24 | 2020-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1225 | y | ranked | 259 | 2.2 |
| trial_pasc_D008790 | popularity_transfer_mesh | 36 | 2019-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1201 | y | ranked | 264 | 3.1 |
| trial_pasc_D008790 | abc_transfer_mesh | 6 | 2021-09-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1297 | y | ranked | 460 | 2.8 |
| trial_pasc_D008790 | abc_transfer_mesh | 12 | 2021-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1293 | y | ranked | 471 | 2.4 |
| trial_pasc_D008790 | abc_transfer_mesh | 24 | 2020-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1213 | y | ranked | 338 | 2.3 |
| trial_pasc_D008790 | abc_transfer_mesh | 36 | 2019-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1159 | y | ranked | 275 | 1.8 |
| trial_pasc_D008790 | dwpc_transfer_mesh | 6 | 2021-09-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1412 | y | ranked | 515 | 3.7 |
| trial_pasc_D008790 | dwpc_transfer_mesh | 12 | 2021-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1382 | y | ranked | 317 | 1.9 |
| trial_pasc_D008790 | dwpc_transfer_mesh | 24 | 2020-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1329 | y | ranked | 336 | 1.7 |
| trial_pasc_D008790 | dwpc_transfer_mesh | 36 | 2019-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1272 | y | ranked | 283 | 1.5 |
| trial_pasc_D008790 | popularity_mesh | 6 | 2021-09-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1571 | y | ranked | 348 | 0.7 |
| trial_pasc_D008790 | popularity_mesh | 12 | 2021-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1622 | y | ranked | 385 | 0.6 |
| trial_pasc_D008790 | popularity_mesh | 24 | 2020-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1616 | y | ranked | 498 | 0.7 |
| trial_pasc_D008790 | popularity_mesh | 36 | 2019-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1597 | y | ranked | 478 | 0.6 |
| trial_pasc_D024482 | popularity_transfer_mesh | 6 | 2021-12-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1319 | y | ranked | 950 | 1.4 |
| trial_pasc_D024482 | popularity_transfer_mesh | 12 | 2021-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1325 | y | ranked | 954 | 1.2 |
| trial_pasc_D024482 | popularity_transfer_mesh | 24 | 2020-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1265 | y | absent | - | 1.0 |
| trial_pasc_D024482 | popularity_transfer_mesh | 36 | 2019-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1205 | y | absent | - | 1.0 |
| trial_pasc_D024482 | abc_transfer_mesh | 6 | 2021-12-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1268 | y | ranked | 959 | 3.1 |
| trial_pasc_D024482 | abc_transfer_mesh | 12 | 2021-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1290 | y | ranked | 937 | 2.8 |
| trial_pasc_D024482 | abc_transfer_mesh | 24 | 2020-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1268 | y | absent | - | 2.8 |
| trial_pasc_D024482 | abc_transfer_mesh | 36 | 2019-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1175 | y | absent | - | 1.9 |
| trial_pasc_D024482 | dwpc_transfer_mesh | 6 | 2021-12-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1381 | y | ranked | 1032 | 3.7 |
| trial_pasc_D024482 | dwpc_transfer_mesh | 12 | 2021-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1380 | y | ranked | 809 | 2.2 |
| trial_pasc_D024482 | dwpc_transfer_mesh | 24 | 2020-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1364 | y | absent | - | 1.7 |
| trial_pasc_D024482 | dwpc_transfer_mesh | 36 | 2019-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1284 | y | absent | - | 1.6 |
| trial_pasc_D024482 | popularity_mesh | 6 | 2021-12-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1538 | y | ranked | 1081 | 0.7 |
| trial_pasc_D024482 | popularity_mesh | 12 | 2021-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1596 | y | ranked | 1139 | 0.8 |
| trial_pasc_D024482 | popularity_mesh | 24 | 2020-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1603 | y | ranked | 1386 | 0.6 |
| trial_pasc_D024482 | popularity_mesh | 36 | 2019-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1597 | y | ranked | 1376 | 0.6 |
| trial_pasc_D002762 | popularity_transfer_mesh | 6 | 2021-12-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1319 | y | ranked | 38 | 1.3 |
| trial_pasc_D002762 | popularity_transfer_mesh | 12 | 2021-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1325 | y | ranked | 60 | 1.3 |
| trial_pasc_D002762 | popularity_transfer_mesh | 24 | 2020-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1265 | y | ranked | 163 | 1.0 |
| trial_pasc_D002762 | popularity_transfer_mesh | 36 | 2019-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1205 | y | ranked | 168 | 0.9 |
| trial_pasc_D002762 | abc_transfer_mesh | 6 | 2021-12-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1268 | y | ranked | 25 | 1.5 |
| trial_pasc_D002762 | abc_transfer_mesh | 12 | 2021-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1290 | y | ranked | 37 | 1.4 |
| trial_pasc_D002762 | abc_transfer_mesh | 24 | 2020-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1268 | y | ranked | 100 | 1.2 |
| trial_pasc_D002762 | abc_transfer_mesh | 36 | 2019-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1175 | y | ranked | 120 | 1.1 |
| trial_pasc_D002762 | dwpc_transfer_mesh | 6 | 2021-12-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1381 | y | ranked | 29 | 1.8 |
| trial_pasc_D002762 | dwpc_transfer_mesh | 12 | 2021-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1380 | y | ranked | 63 | 1.5 |
| trial_pasc_D002762 | dwpc_transfer_mesh | 24 | 2020-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1364 | y | ranked | 268 | 1.3 |
| trial_pasc_D002762 | dwpc_transfer_mesh | 36 | 2019-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1284 | y | ranked | 208 | 1.2 |
| trial_pasc_D002762 | popularity_mesh | 6 | 2021-12-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1538 | y | ranked | 39 | 0.6 |
| trial_pasc_D002762 | popularity_mesh | 12 | 2021-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1596 | y | ranked | 53 | 0.7 |
| trial_pasc_D002762 | popularity_mesh | 24 | 2020-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1603 | y | ranked | 81 | 0.6 |
| trial_pasc_D002762 | popularity_mesh | 36 | 2019-06-01 | 2022-06-01 | 2022-12-07 | 2022-06-01 | 1597 | y | ranked | 87 | 0.6 |
| trial_pasc_D010868 | popularity_transfer_mesh | 6 | 2022-04-01 | 2022-10-01 | - | 2022-10-01 | 1314 | y | absent | - | 1.3 |
| trial_pasc_D010868 | popularity_transfer_mesh | 12 | 2021-10-01 | 2022-10-01 | - | 2022-10-01 | 1322 | y | absent | - | 1.3 |
| trial_pasc_D010868 | popularity_transfer_mesh | 24 | 2020-10-01 | 2022-10-01 | - | 2022-10-01 | 1311 | y | absent | - | 1.1 |
| trial_pasc_D010868 | popularity_transfer_mesh | 36 | 2019-10-01 | 2022-10-01 | - | 2022-10-01 | 1214 | y | absent | - | 0.9 |
| trial_pasc_D010868 | abc_transfer_mesh | 6 | 2022-04-01 | 2022-10-01 | - | 2022-10-01 | 1231 | y | absent | - | 3.5 |
| trial_pasc_D010868 | abc_transfer_mesh | 12 | 2021-10-01 | 2022-10-01 | - | 2022-10-01 | 1288 | y | ranked | 1108 | 3.0 |
| trial_pasc_D010868 | abc_transfer_mesh | 24 | 2020-10-01 | 2022-10-01 | - | 2022-10-01 | 1342 | y | ranked | 1341 | 3.7 |
| trial_pasc_D010868 | abc_transfer_mesh | 36 | 2019-10-01 | 2022-10-01 | - | 2022-10-01 | 1187 | y | ranked | 1139 | 1.9 |
| trial_pasc_D010868 | dwpc_transfer_mesh | 6 | 2022-04-01 | 2022-10-01 | - | 2022-10-01 | 1333 | y | absent | - | 3.0 |
| trial_pasc_D010868 | dwpc_transfer_mesh | 12 | 2021-10-01 | 2022-10-01 | - | 2022-10-01 | 1400 | y | ranked | 1248 | 1.8 |
| trial_pasc_D010868 | dwpc_transfer_mesh | 24 | 2020-10-01 | 2022-10-01 | - | 2022-10-01 | 1424 | y | ranked | 1319 | 1.7 |
| trial_pasc_D010868 | dwpc_transfer_mesh | 36 | 2019-10-01 | 2022-10-01 | - | 2022-10-01 | 1306 | y | ranked | 797 | 1.4 |
| trial_pasc_D010868 | popularity_mesh | 6 | 2022-04-01 | 2022-10-01 | - | 2022-10-01 | 1555 | y | ranked | 1362 | 0.6 |
| trial_pasc_D010868 | popularity_mesh | 12 | 2021-10-01 | 2022-10-01 | - | 2022-10-01 | 1556 | y | ranked | 1365 | 0.6 |
| trial_pasc_D010868 | popularity_mesh | 24 | 2020-10-01 | 2022-10-01 | - | 2022-10-01 | 1569 | y | ranked | 1366 | 0.6 |
| trial_pasc_D010868 | popularity_mesh | 36 | 2019-10-01 | 2022-10-01 | - | 2022-10-01 | 1597 | y | ranked | 1390 | 0.5 |
| trial_pasc_D001241 | popularity_transfer_mesh | 6 | 2022-06-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1299 | y | known | - | 1.3 |
| trial_pasc_D001241 | popularity_transfer_mesh | 12 | 2021-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1319 | y | known | - | 1.3 |
| trial_pasc_D001241 | popularity_transfer_mesh | 24 | 2020-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1323 | y | ranked | 36 | 1.0 |
| trial_pasc_D001241 | popularity_transfer_mesh | 36 | 2019-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1215 | y | ranked | 77 | 1.0 |
| trial_pasc_D001241 | abc_transfer_mesh | 6 | 2022-06-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1210 | y | known | - | 3.0 |
| trial_pasc_D001241 | abc_transfer_mesh | 12 | 2021-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1272 | y | known | - | 3.1 |
| trial_pasc_D001241 | abc_transfer_mesh | 24 | 2020-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1360 | y | ranked | 25 | 3.9 |
| trial_pasc_D001241 | abc_transfer_mesh | 36 | 2019-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1200 | y | ranked | 79 | 1.8 |
| trial_pasc_D001241 | dwpc_transfer_mesh | 6 | 2022-06-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1325 | y | known | - | 2.4 |
| trial_pasc_D001241 | dwpc_transfer_mesh | 12 | 2021-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1385 | y | known | - | 1.8 |
| trial_pasc_D001241 | dwpc_transfer_mesh | 24 | 2020-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1448 | y | ranked | 68 | 1.6 |
| trial_pasc_D001241 | dwpc_transfer_mesh | 36 | 2019-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1310 | y | ranked | 63 | 1.7 |
| trial_pasc_D001241 | popularity_mesh | 6 | 2022-06-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1534 | y | known | - | 0.7 |
| trial_pasc_D001241 | popularity_mesh | 12 | 2021-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1538 | y | known | - | 0.7 |
| trial_pasc_D001241 | popularity_mesh | 24 | 2020-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1554 | y | ranked | 69 | 0.7 |
| trial_pasc_D001241 | popularity_mesh | 36 | 2019-12-07 | 2022-12-07 | 2021-05-05 | 2022-12-07 | 1597 | y | ranked | 93 | 0.6 |
| trial_pasc_D021122 | popularity_transfer_mesh | 6 | 2022-06-09 | 2022-12-09 | - | 2022-12-09 | 1299 | y | absent | - | 1.4 |
| trial_pasc_D021122 | popularity_transfer_mesh | 12 | 2021-12-09 | 2022-12-09 | - | 2022-12-09 | 1319 | y | absent | - | 1.3 |
| trial_pasc_D021122 | popularity_transfer_mesh | 24 | 2020-12-09 | 2022-12-09 | - | 2022-12-09 | 1323 | y | absent | - | 1.2 |
| trial_pasc_D021122 | popularity_transfer_mesh | 36 | 2019-12-09 | 2022-12-09 | - | 2022-12-09 | 1215 | y | absent | - | 1.1 |
| trial_pasc_D021122 | abc_transfer_mesh | 6 | 2022-06-09 | 2022-12-09 | - | 2022-12-09 | 1210 | y | absent | - | 3.7 |
| trial_pasc_D021122 | abc_transfer_mesh | 12 | 2021-12-09 | 2022-12-09 | - | 2022-12-09 | 1272 | y | absent | - | 3.5 |
| trial_pasc_D021122 | abc_transfer_mesh | 24 | 2020-12-09 | 2022-12-09 | - | 2022-12-09 | 1360 | y | absent | - | 4.4 |
| trial_pasc_D021122 | abc_transfer_mesh | 36 | 2019-12-09 | 2022-12-09 | - | 2022-12-09 | 1200 | y | absent | - | 2.4 |
| trial_pasc_D021122 | dwpc_transfer_mesh | 6 | 2022-06-09 | 2022-12-09 | - | 2022-12-09 | 1325 | y | absent | - | 2.5 |
| trial_pasc_D021122 | dwpc_transfer_mesh | 12 | 2021-12-09 | 2022-12-09 | - | 2022-12-09 | 1385 | y | absent | - | 2.3 |
| trial_pasc_D021122 | dwpc_transfer_mesh | 24 | 2020-12-09 | 2022-12-09 | - | 2022-12-09 | 1448 | y | absent | - | 2.0 |
| trial_pasc_D021122 | dwpc_transfer_mesh | 36 | 2019-12-09 | 2022-12-09 | - | 2022-12-09 | 1310 | y | absent | - | 1.5 |
| trial_pasc_D021122 | popularity_mesh | 6 | 2022-06-09 | 2022-12-09 | - | 2022-12-09 | 1534 | y | absent | - | 0.7 |
| trial_pasc_D021122 | popularity_mesh | 12 | 2021-12-09 | 2022-12-09 | - | 2022-12-09 | 1538 | y | absent | - | 0.7 |
| trial_pasc_D021122 | popularity_mesh | 24 | 2020-12-09 | 2022-12-09 | - | 2022-12-09 | 1554 | y | absent | - | 0.7 |
| trial_pasc_D021122 | popularity_mesh | 36 | 2019-12-09 | 2022-12-09 | - | 2022-12-09 | 1597 | y | absent | - | 0.6 |
| trial_pasc_D019808 | popularity_transfer_mesh | 6 | 2022-06-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1299 | y | absent | - | 1.6 |
| trial_pasc_D019808 | popularity_transfer_mesh | 12 | 2021-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1319 | y | absent | - | 1.7 |
| trial_pasc_D019808 | popularity_transfer_mesh | 24 | 2020-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1323 | y | ranked | 277 | 1.2 |
| trial_pasc_D019808 | popularity_transfer_mesh | 36 | 2019-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1215 | y | ranked | 438 | 1.0 |
| trial_pasc_D019808 | abc_transfer_mesh | 6 | 2022-06-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1211 | y | absent | - | 3.4 |
| trial_pasc_D019808 | abc_transfer_mesh | 12 | 2021-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1274 | y | absent | - | 3.4 |
| trial_pasc_D019808 | abc_transfer_mesh | 24 | 2020-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1358 | y | ranked | 169 | 4.8 |
| trial_pasc_D019808 | abc_transfer_mesh | 36 | 2019-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1202 | y | ranked | 307 | 2.4 |
| trial_pasc_D019808 | dwpc_transfer_mesh | 6 | 2022-06-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1326 | y | absent | - | 2.5 |
| trial_pasc_D019808 | dwpc_transfer_mesh | 12 | 2021-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1386 | y | absent | - | 2.3 |
| trial_pasc_D019808 | dwpc_transfer_mesh | 24 | 2020-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1452 | y | ranked | 86 | 1.8 |
| trial_pasc_D019808 | dwpc_transfer_mesh | 36 | 2019-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1311 | y | ranked | 184 | 1.5 |
| trial_pasc_D019808 | popularity_mesh | 6 | 2022-06-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1534 | y | absent | - | 0.8 |
| trial_pasc_D019808 | popularity_mesh | 12 | 2021-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1538 | y | absent | - | 0.7 |
| trial_pasc_D019808 | popularity_mesh | 24 | 2020-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1554 | y | ranked | 420 | 0.6 |
| trial_pasc_D019808 | popularity_mesh | 36 | 2019-12-12 | 2022-12-12 | 2025-08-08 | 2022-12-12 | 1597 | y | ranked | 457 | 0.6 |
| trial_pasc_D009536 | popularity_transfer_mesh | 6 | 2022-07-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1298 | y | known | - | 1.4 |
| trial_pasc_D009536 | popularity_transfer_mesh | 12 | 2022-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1315 | y | absent | - | 1.4 |
| trial_pasc_D009536 | popularity_transfer_mesh | 24 | 2021-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1327 | y | ranked | 338 | 1.1 |
| trial_pasc_D009536 | popularity_transfer_mesh | 36 | 2020-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1217 | y | ranked | 523 | 1.0 |
| trial_pasc_D009536 | abc_transfer_mesh | 6 | 2022-07-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1214 | y | known | - | 3.3 |
| trial_pasc_D009536 | abc_transfer_mesh | 12 | 2022-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1260 | y | absent | - | 2.8 |
| trial_pasc_D009536 | abc_transfer_mesh | 24 | 2021-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1315 | y | ranked | 379 | 2.4 |
| trial_pasc_D009536 | abc_transfer_mesh | 36 | 2020-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1188 | y | ranked | 714 | 1.9 |
| trial_pasc_D009536 | dwpc_transfer_mesh | 6 | 2022-07-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1326 | y | known | - | 2.3 |
| trial_pasc_D009536 | dwpc_transfer_mesh | 12 | 2022-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1352 | y | absent | - | 2.0 |
| trial_pasc_D009536 | dwpc_transfer_mesh | 24 | 2021-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1401 | y | ranked | 387 | 1.8 |
| trial_pasc_D009536 | dwpc_transfer_mesh | 36 | 2020-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1301 | y | ranked | 654 | 1.5 |
| trial_pasc_D009536 | popularity_mesh | 6 | 2022-07-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1528 | y | known | - | 0.6 |
| trial_pasc_D009536 | popularity_mesh | 12 | 2022-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1584 | y | absent | - | 0.6 |
| trial_pasc_D009536 | popularity_mesh | 24 | 2021-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1646 | y | ranked | 304 | 0.6 |
| trial_pasc_D009536 | popularity_mesh | 36 | 2020-01-28 | 2023-01-30 | 2022-04-13 | 2023-01-30 | 1616 | y | ranked | 482 | 0.6 |
| trial_pasc_D000077594 | popularity_transfer_mesh | 6 | 2022-08-01 | 2023-02-01 | - | 2023-02-01 | 1296 | y | ranked | 98 | 1.3 |
| trial_pasc_D000077594 | popularity_transfer_mesh | 12 | 2022-02-01 | 2023-02-01 | - | 2023-02-01 | 1315 | y | ranked | 124 | 1.4 |
| trial_pasc_D000077594 | popularity_transfer_mesh | 24 | 2021-02-01 | 2023-02-01 | - | 2023-02-01 | 1326 | y | ranked | 249 | 1.2 |
| trial_pasc_D000077594 | popularity_transfer_mesh | 36 | 2020-02-01 | 2023-02-01 | - | 2023-02-01 | 1224 | y | ranked | 559 | 1.0 |
| trial_pasc_D000077594 | abc_transfer_mesh | 6 | 2022-08-01 | 2023-02-01 | - | 2023-02-01 | 1208 | y | ranked | 112 | 3.5 |
| trial_pasc_D000077594 | abc_transfer_mesh | 12 | 2022-02-01 | 2023-02-01 | - | 2023-02-01 | 1242 | y | ranked | 100 | 2.9 |
| trial_pasc_D000077594 | abc_transfer_mesh | 24 | 2021-02-01 | 2023-02-01 | - | 2023-02-01 | 1298 | y | ranked | 151 | 2.4 |
| trial_pasc_D000077594 | abc_transfer_mesh | 36 | 2020-02-01 | 2023-02-01 | - | 2023-02-01 | 1187 | y | ranked | 570 | 2.7 |
| trial_pasc_D000077594 | dwpc_transfer_mesh | 6 | 2022-08-01 | 2023-02-01 | - | 2023-02-01 | 1314 | y | ranked | 160 | 2.9 |
| trial_pasc_D000077594 | dwpc_transfer_mesh | 12 | 2022-02-01 | 2023-02-01 | - | 2023-02-01 | 1338 | y | ranked | 184 | 2.0 |
| trial_pasc_D000077594 | dwpc_transfer_mesh | 24 | 2021-02-01 | 2023-02-01 | - | 2023-02-01 | 1385 | y | ranked | 312 | 1.7 |
| trial_pasc_D000077594 | dwpc_transfer_mesh | 36 | 2020-02-01 | 2023-02-01 | - | 2023-02-01 | 1306 | y | ranked | 839 | 1.4 |
| trial_pasc_D000077594 | popularity_mesh | 6 | 2022-08-01 | 2023-02-01 | - | 2023-02-01 | 1517 | y | ranked | 86 | 0.7 |
| trial_pasc_D000077594 | popularity_mesh | 12 | 2022-02-01 | 2023-02-01 | - | 2023-02-01 | 1568 | y | ranked | 104 | 0.6 |
| trial_pasc_D000077594 | popularity_mesh | 24 | 2021-02-01 | 2023-02-01 | - | 2023-02-01 | 1633 | y | ranked | 172 | 0.5 |
| trial_pasc_D000077594 | popularity_mesh | 36 | 2020-02-01 | 2023-02-01 | - | 2023-02-01 | 1616 | y | ranked | 269 | 0.5 |
| trial_pasc_D010431 | popularity_transfer_mesh | 6 | 2022-11-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1281 | y | ranked | 141 | 1.2 |
| trial_pasc_D010431 | popularity_transfer_mesh | 12 | 2022-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1305 | y | ranked | 156 | 1.4 |
| trial_pasc_D010431 | popularity_transfer_mesh | 24 | 2021-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1319 | y | ranked | 217 | 1.1 |
| trial_pasc_D010431 | popularity_transfer_mesh | 36 | 2020-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1250 | y | ranked | 606 | 0.9 |
| trial_pasc_D010431 | abc_transfer_mesh | 6 | 2022-11-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1188 | y | ranked | 82 | 3.3 |
| trial_pasc_D010431 | abc_transfer_mesh | 12 | 2022-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1220 | y | ranked | 96 | 2.8 |
| trial_pasc_D010431 | abc_transfer_mesh | 24 | 2021-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1289 | y | ranked | 141 | 2.8 |
| trial_pasc_D010431 | abc_transfer_mesh | 36 | 2020-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1265 | y | ranked | 637 | 3.0 |
| trial_pasc_D010431 | dwpc_transfer_mesh | 6 | 2022-11-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1299 | y | ranked | 96 | 3.2 |
| trial_pasc_D010431 | dwpc_transfer_mesh | 12 | 2022-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1333 | y | ranked | 101 | 2.0 |
| trial_pasc_D010431 | dwpc_transfer_mesh | 24 | 2021-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1382 | y | ranked | 221 | 1.7 |
| trial_pasc_D010431 | dwpc_transfer_mesh | 36 | 2020-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1378 | y | ranked | 641 | 1.4 |
| trial_pasc_D010431 | popularity_mesh | 6 | 2022-11-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1481 | y | ranked | 105 | 0.6 |
| trial_pasc_D010431 | popularity_mesh | 12 | 2022-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1543 | y | ranked | 129 | 0.6 |
| trial_pasc_D010431 | popularity_mesh | 24 | 2021-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1597 | y | ranked | 178 | 0.6 |
| trial_pasc_D010431 | popularity_mesh | 36 | 2020-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1615 | y | ranked | 313 | 0.6 |
| trial_pasc_D005419 | popularity_transfer_mesh | 6 | 2023-02-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1277 | y | known | - | 1.4 |
| trial_pasc_D005419 | popularity_transfer_mesh | 12 | 2022-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1296 | y | known | - | 1.2 |
| trial_pasc_D005419 | popularity_transfer_mesh | 24 | 2021-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1328 | y | known | - | 1.2 |
| trial_pasc_D005419 | popularity_transfer_mesh | 36 | 2020-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1285 | y | absent | - | 1.0 |
| trial_pasc_D005419 | abc_transfer_mesh | 6 | 2023-02-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1184 | y | known | - | 3.5 |
| trial_pasc_D005419 | abc_transfer_mesh | 12 | 2022-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1208 | y | known | - | 3.1 |
| trial_pasc_D005419 | abc_transfer_mesh | 24 | 2021-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1296 | y | known | - | 2.6 |
| trial_pasc_D005419 | abc_transfer_mesh | 36 | 2020-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1314 | y | absent | - | 3.2 |
| trial_pasc_D005419 | dwpc_transfer_mesh | 6 | 2023-02-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1278 | y | known | - | 2.2 |
| trial_pasc_D005419 | dwpc_transfer_mesh | 12 | 2022-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1314 | y | known | - | 2.2 |
| trial_pasc_D005419 | dwpc_transfer_mesh | 24 | 2021-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1403 | y | known | - | 1.8 |
| trial_pasc_D005419 | dwpc_transfer_mesh | 36 | 2020-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1406 | y | absent | - | 1.5 |
| trial_pasc_D005419 | popularity_mesh | 6 | 2023-02-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1527 | y | known | - | 0.6 |
| trial_pasc_D005419 | popularity_mesh | 12 | 2022-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1517 | y | known | - | 0.6 |
| trial_pasc_D005419 | popularity_mesh | 24 | 2021-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1580 | y | known | - | 0.6 |
| trial_pasc_D005419 | popularity_mesh | 36 | 2020-08-01 | 2023-08-01 | 2021-06-28 | 2023-08-01 | 1576 | y | absent | - | 0.6 |
| trial_pasc_D000493 | popularity_transfer_mesh | 6 | 2023-03-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1277 | y | ranked | 198 | 1.4 |
| trial_pasc_D000493 | popularity_transfer_mesh | 12 | 2022-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1288 | y | ranked | 224 | 1.3 |
| trial_pasc_D000493 | popularity_transfer_mesh | 24 | 2021-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1332 | y | ranked | 333 | 1.1 |
| trial_pasc_D000493 | popularity_transfer_mesh | 36 | 2020-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1302 | y | ranked | 475 | 0.9 |
| trial_pasc_D000493 | abc_transfer_mesh | 6 | 2023-03-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1173 | y | ranked | 135 | 3.0 |
| trial_pasc_D000493 | abc_transfer_mesh | 12 | 2022-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1195 | y | ranked | 153 | 3.0 |
| trial_pasc_D000493 | abc_transfer_mesh | 24 | 2021-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1300 | y | ranked | 152 | 2.5 |
| trial_pasc_D000493 | abc_transfer_mesh | 36 | 2020-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1334 | y | ranked | 263 | 3.4 |
| trial_pasc_D000493 | dwpc_transfer_mesh | 6 | 2023-03-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1280 | y | ranked | 58 | 2.2 |
| trial_pasc_D000493 | dwpc_transfer_mesh | 12 | 2022-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1303 | y | ranked | 77 | 2.3 |
| trial_pasc_D000493 | dwpc_transfer_mesh | 24 | 2021-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1410 | y | ranked | 123 | 2.0 |
| trial_pasc_D000493 | dwpc_transfer_mesh | 36 | 2020-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1416 | y | ranked | 474 | 3.6 |
| trial_pasc_D000493 | popularity_mesh | 6 | 2023-03-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1522 | y | ranked | 249 | 0.6 |
| trial_pasc_D000493 | popularity_mesh | 12 | 2022-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1504 | y | ranked | 270 | 0.6 |
| trial_pasc_D000493 | popularity_mesh | 24 | 2021-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1571 | y | ranked | 385 | 0.6 |
| trial_pasc_D000493 | popularity_mesh | 36 | 2020-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1573 | y | ranked | 423 | 0.6 |
| trial_pasc_D001507 | popularity_transfer_mesh | 6 | 2023-03-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1277 | y | absent | - | 1.3 |
| trial_pasc_D001507 | popularity_transfer_mesh | 12 | 2022-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1288 | y | absent | - | 1.2 |
| trial_pasc_D001507 | popularity_transfer_mesh | 24 | 2021-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1332 | y | ranked | 756 | 1.2 |
| trial_pasc_D001507 | popularity_transfer_mesh | 36 | 2020-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1302 | y | ranked | 747 | 1.1 |
| trial_pasc_D001507 | abc_transfer_mesh | 6 | 2023-03-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1174 | y | absent | - | 3.7 |
| trial_pasc_D001507 | abc_transfer_mesh | 12 | 2022-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1198 | y | absent | - | 2.6 |
| trial_pasc_D001507 | abc_transfer_mesh | 24 | 2021-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1296 | y | ranked | 878 | 2.6 |
| trial_pasc_D001507 | abc_transfer_mesh | 36 | 2020-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1343 | y | ranked | 1172 | 2.7 |
| trial_pasc_D001507 | dwpc_transfer_mesh | 6 | 2023-03-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1280 | y | absent | - | 3.2 |
| trial_pasc_D001507 | dwpc_transfer_mesh | 12 | 2022-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1307 | y | absent | - | 2.9 |
| trial_pasc_D001507 | dwpc_transfer_mesh | 24 | 2021-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1412 | y | ranked | 821 | 2.8 |
| trial_pasc_D001507 | dwpc_transfer_mesh | 36 | 2020-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1423 | y | ranked | 1208 | 2.9 |
| trial_pasc_D001507 | popularity_mesh | 6 | 2023-03-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1522 | y | absent | - | 0.5 |
| trial_pasc_D001507 | popularity_mesh | 12 | 2022-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1504 | y | absent | - | 0.5 |
| trial_pasc_D001507 | popularity_mesh | 24 | 2021-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1571 | y | ranked | 863 | 0.5 |
| trial_pasc_D001507 | popularity_mesh | 36 | 2020-09-05 | 2023-09-05 | 2023-04-26 | 2023-09-05 | 1573 | y | ranked | 915 | 0.4 |
| trial_pasc_D053590 | popularity_transfer_mesh | 6 | 2023-03-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1277 | y | known | - | 1.1 |
| trial_pasc_D053590 | popularity_transfer_mesh | 12 | 2022-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1288 | y | known | - | 1.0 |
| trial_pasc_D053590 | popularity_transfer_mesh | 24 | 2021-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1332 | y | absent | - | 0.9 |
| trial_pasc_D053590 | popularity_transfer_mesh | 36 | 2020-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1302 | y | ranked | 42 | 0.8 |
| trial_pasc_D053590 | abc_transfer_mesh | 6 | 2023-03-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1174 | y | known | - | 2.8 |
| trial_pasc_D053590 | abc_transfer_mesh | 12 | 2022-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1198 | y | known | - | 2.8 |
| trial_pasc_D053590 | abc_transfer_mesh | 24 | 2021-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1296 | y | absent | - | 2.5 |
| trial_pasc_D053590 | abc_transfer_mesh | 36 | 2020-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1343 | y | ranked | 28 | 3.2 |
| trial_pasc_D053590 | dwpc_transfer_mesh | 6 | 2023-03-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1280 | y | known | - | 2.1 |
| trial_pasc_D053590 | dwpc_transfer_mesh | 12 | 2022-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1307 | y | known | - | 2.0 |
| trial_pasc_D053590 | dwpc_transfer_mesh | 24 | 2021-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1412 | y | absent | - | 1.8 |
| trial_pasc_D053590 | dwpc_transfer_mesh | 36 | 2020-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1423 | y | ranked | 24 | 3.5 |
| trial_pasc_D053590 | popularity_mesh | 6 | 2023-03-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1522 | y | known | - | 0.6 |
| trial_pasc_D053590 | popularity_mesh | 12 | 2022-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1504 | y | known | - | 0.6 |
| trial_pasc_D053590 | popularity_mesh | 24 | 2021-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1571 | y | absent | - | 0.5 |
| trial_pasc_D053590 | popularity_mesh | 36 | 2020-09-06 | 2023-09-06 | 2022-04-11 | 2023-09-06 | 1573 | y | ranked | 73 | 0.6 |
| trial_pasc_D008775 | popularity_transfer_mesh | 6 | 2023-04-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1279 | y | known | - | 1.4 |
| trial_pasc_D008775 | popularity_transfer_mesh | 12 | 2022-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1285 | y | known | - | 1.2 |
| trial_pasc_D008775 | popularity_transfer_mesh | 24 | 2021-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1322 | y | known | - | 1.0 |
| trial_pasc_D008775 | popularity_transfer_mesh | 36 | 2020-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1311 | y | known | - | 0.9 |
| trial_pasc_D008775 | abc_transfer_mesh | 6 | 2023-04-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1172 | y | known | - | 3.3 |
| trial_pasc_D008775 | abc_transfer_mesh | 12 | 2022-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1190 | y | known | - | 3.0 |
| trial_pasc_D008775 | abc_transfer_mesh | 24 | 2021-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1288 | y | known | - | 2.6 |
| trial_pasc_D008775 | abc_transfer_mesh | 36 | 2020-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1342 | y | known | - | 3.3 |
| trial_pasc_D008775 | dwpc_transfer_mesh | 6 | 2023-04-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1275 | y | known | - | 3.8 |
| trial_pasc_D008775 | dwpc_transfer_mesh | 12 | 2022-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1295 | y | known | - | 3.6 |
| trial_pasc_D008775 | dwpc_transfer_mesh | 24 | 2021-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1400 | y | known | - | 3.6 |
| trial_pasc_D008775 | dwpc_transfer_mesh | 36 | 2020-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1424 | y | known | - | 4.1 |
| trial_pasc_D008775 | popularity_mesh | 6 | 2023-04-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1519 | y | known | - | 0.6 |
| trial_pasc_D008775 | popularity_mesh | 12 | 2022-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1492 | y | known | - | 0.6 |
| trial_pasc_D008775 | popularity_mesh | 24 | 2021-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1556 | y | known | - | 0.6 |
| trial_pasc_D008775 | popularity_mesh | 36 | 2020-10-01 | 2023-10-01 | 2020-06-01 | 2023-10-01 | 1569 | y | known | - | 0.6 |
| trial_pasc_D012450 | popularity_transfer_mesh | 6 | 2023-04-01 | 2023-10-01 | - | 2023-10-01 | 1279 | y | absent | - | 1.3 |
| trial_pasc_D012450 | popularity_transfer_mesh | 12 | 2022-10-01 | 2023-10-01 | - | 2023-10-01 | 1285 | y | absent | - | 1.3 |
| trial_pasc_D012450 | popularity_transfer_mesh | 24 | 2021-10-01 | 2023-10-01 | - | 2023-10-01 | 1322 | y | absent | - | 1.1 |
| trial_pasc_D012450 | popularity_transfer_mesh | 36 | 2020-10-01 | 2023-10-01 | - | 2023-10-01 | 1311 | y | absent | - | 1.1 |
| trial_pasc_D012450 | abc_transfer_mesh | 6 | 2023-04-01 | 2023-10-01 | - | 2023-10-01 | 1172 | y | absent | - | 2.8 |
| trial_pasc_D012450 | abc_transfer_mesh | 12 | 2022-10-01 | 2023-10-01 | - | 2023-10-01 | 1190 | y | absent | - | 2.6 |
| trial_pasc_D012450 | abc_transfer_mesh | 24 | 2021-10-01 | 2023-10-01 | - | 2023-10-01 | 1288 | y | absent | - | 2.5 |
| trial_pasc_D012450 | abc_transfer_mesh | 36 | 2020-10-01 | 2023-10-01 | - | 2023-10-01 | 1342 | y | absent | - | 2.7 |
| trial_pasc_D012450 | dwpc_transfer_mesh | 6 | 2023-04-01 | 2023-10-01 | - | 2023-10-01 | 1275 | y | absent | - | 1.9 |
| trial_pasc_D012450 | dwpc_transfer_mesh | 12 | 2022-10-01 | 2023-10-01 | - | 2023-10-01 | 1295 | y | absent | - | 1.9 |
| trial_pasc_D012450 | dwpc_transfer_mesh | 24 | 2021-10-01 | 2023-10-01 | - | 2023-10-01 | 1400 | y | absent | - | 1.7 |
| trial_pasc_D012450 | dwpc_transfer_mesh | 36 | 2020-10-01 | 2023-10-01 | - | 2023-10-01 | 1424 | y | absent | - | 3.5 |
| trial_pasc_D012450 | popularity_mesh | 6 | 2023-04-01 | 2023-10-01 | - | 2023-10-01 | 1519 | y | absent | - | 0.5 |
| trial_pasc_D012450 | popularity_mesh | 12 | 2022-10-01 | 2023-10-01 | - | 2023-10-01 | 1492 | y | absent | - | 0.5 |
| trial_pasc_D012450 | popularity_mesh | 24 | 2021-10-01 | 2023-10-01 | - | 2023-10-01 | 1556 | y | absent | - | 0.5 |
| trial_pasc_D012450 | popularity_mesh | 36 | 2020-10-01 | 2023-10-01 | - | 2023-10-01 | 1569 | y | absent | - | 0.5 |
| trial_pasc_D000069583 | popularity_transfer_mesh | 6 | 2023-04-24 | 2023-10-24 | - | 2023-10-24 | 1279 | y | ranked | 1 | 1.2 |
| trial_pasc_D000069583 | popularity_transfer_mesh | 12 | 2022-10-24 | 2023-10-24 | - | 2023-10-24 | 1285 | y | ranked | 1 | 1.2 |
| trial_pasc_D000069583 | popularity_transfer_mesh | 24 | 2021-10-24 | 2023-10-24 | - | 2023-10-24 | 1322 | y | ranked | 3 | 1.2 |
| trial_pasc_D000069583 | popularity_transfer_mesh | 36 | 2020-10-24 | 2023-10-24 | - | 2023-10-24 | 1311 | y | ranked | 5 | 1.0 |
| trial_pasc_D000069583 | abc_transfer_mesh | 6 | 2023-04-24 | 2023-10-24 | - | 2023-10-24 | 1177 | y | ranked | 5 | 2.8 |
| trial_pasc_D000069583 | abc_transfer_mesh | 12 | 2022-10-24 | 2023-10-24 | - | 2023-10-24 | 1184 | y | ranked | 5 | 2.7 |
| trial_pasc_D000069583 | abc_transfer_mesh | 24 | 2021-10-24 | 2023-10-24 | - | 2023-10-24 | 1295 | y | ranked | 12 | 2.5 |
| trial_pasc_D000069583 | abc_transfer_mesh | 36 | 2020-10-24 | 2023-10-24 | - | 2023-10-24 | 1355 | y | ranked | 20 | 3.3 |
| trial_pasc_D000069583 | dwpc_transfer_mesh | 6 | 2023-04-24 | 2023-10-24 | - | 2023-10-24 | 1279 | y | ranked | 6 | 3.5 |
| trial_pasc_D000069583 | dwpc_transfer_mesh | 12 | 2022-10-24 | 2023-10-24 | - | 2023-10-24 | 1303 | y | ranked | 8 | 3.1 |
| trial_pasc_D000069583 | dwpc_transfer_mesh | 24 | 2021-10-24 | 2023-10-24 | - | 2023-10-24 | 1403 | y | ranked | 16 | 3.0 |
| trial_pasc_D000069583 | dwpc_transfer_mesh | 36 | 2020-10-24 | 2023-10-24 | - | 2023-10-24 | 1439 | y | ranked | 192 | 3.6 |
| trial_pasc_D000069583 | popularity_mesh | 6 | 2023-04-24 | 2023-10-24 | - | 2023-10-24 | 1519 | y | ranked | 7 | 0.5 |
| trial_pasc_D000069583 | popularity_mesh | 12 | 2022-10-24 | 2023-10-24 | - | 2023-10-24 | 1492 | y | ranked | 7 | 0.6 |
| trial_pasc_D000069583 | popularity_mesh | 24 | 2021-10-24 | 2023-10-24 | - | 2023-10-24 | 1556 | y | ranked | 11 | 0.5 |
| trial_pasc_D000069583 | popularity_mesh | 36 | 2020-10-24 | 2023-10-24 | - | 2023-10-24 | 1569 | y | ranked | 21 | 0.5 |
| trial_pasc_D012333 | popularity_transfer_mesh | 6 | 2023-04-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1279 | y | known | - | 1.1 |
| trial_pasc_D012333 | popularity_transfer_mesh | 12 | 2022-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1285 | y | known | - | 1.1 |
| trial_pasc_D012333 | popularity_transfer_mesh | 24 | 2021-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1322 | y | known | - | 0.9 |
| trial_pasc_D012333 | popularity_transfer_mesh | 36 | 2020-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1311 | y | absent | - | 0.9 |
| trial_pasc_D012333 | abc_transfer_mesh | 6 | 2023-04-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1177 | y | known | - | 2.7 |
| trial_pasc_D012333 | abc_transfer_mesh | 12 | 2022-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1185 | y | known | - | 2.7 |
| trial_pasc_D012333 | abc_transfer_mesh | 24 | 2021-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1295 | y | known | - | 2.3 |
| trial_pasc_D012333 | abc_transfer_mesh | 36 | 2020-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1356 | y | absent | - | 3.1 |
| trial_pasc_D012333 | dwpc_transfer_mesh | 6 | 2023-04-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1279 | y | known | - | 1.9 |
| trial_pasc_D012333 | dwpc_transfer_mesh | 12 | 2022-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1302 | y | known | - | 3.1 |
| trial_pasc_D012333 | dwpc_transfer_mesh | 24 | 2021-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1403 | y | known | - | 2.9 |
| trial_pasc_D012333 | dwpc_transfer_mesh | 36 | 2020-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1440 | y | absent | - | 3.4 |
| trial_pasc_D012333 | popularity_mesh | 6 | 2023-04-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1519 | y | known | - | 0.5 |
| trial_pasc_D012333 | popularity_mesh | 12 | 2022-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1492 | y | known | - | 0.7 |
| trial_pasc_D012333 | popularity_mesh | 24 | 2021-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1556 | y | known | - | 0.6 |
| trial_pasc_D012333 | popularity_mesh | 36 | 2020-10-28 | 2023-10-30 | 2021-05-01 | 2023-10-30 | 1569 | y | absent | - | 0.6 |
| trial_pasc_D000077559 | popularity_transfer_mesh | 6 | 2023-06-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1277 | y | ranked | 930 | 1.4 |
| trial_pasc_D000077559 | popularity_transfer_mesh | 12 | 2022-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1284 | y | ranked | 930 | 1.1 |
| trial_pasc_D000077559 | popularity_transfer_mesh | 24 | 2021-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1319 | y | ranked | 963 | 1.1 |
| trial_pasc_D000077559 | popularity_transfer_mesh | 36 | 2020-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1323 | y | ranked | 957 | 0.8 |
| trial_pasc_D000077559 | abc_transfer_mesh | 6 | 2023-06-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1181 | y | absent | - | 2.8 |
| trial_pasc_D000077559 | abc_transfer_mesh | 12 | 2022-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1183 | y | absent | - | 2.7 |
| trial_pasc_D000077559 | abc_transfer_mesh | 24 | 2021-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1268 | y | absent | - | 2.4 |
| trial_pasc_D000077559 | abc_transfer_mesh | 36 | 2020-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1353 | y | absent | - | 3.6 |
| trial_pasc_D000077559 | dwpc_transfer_mesh | 6 | 2023-06-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1283 | y | absent | - | 3.5 |
| trial_pasc_D000077559 | dwpc_transfer_mesh | 12 | 2022-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1293 | y | absent | - | 1.9 |
| trial_pasc_D000077559 | dwpc_transfer_mesh | 24 | 2021-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1381 | y | absent | - | 1.8 |
| trial_pasc_D000077559 | dwpc_transfer_mesh | 36 | 2020-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1443 | y | absent | - | 4.0 |
| trial_pasc_D000077559 | popularity_mesh | 6 | 2023-06-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1508 | y | ranked | 1393 | 0.6 |
| trial_pasc_D000077559 | popularity_mesh | 12 | 2022-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1477 | y | ranked | 1378 | 0.6 |
| trial_pasc_D000077559 | popularity_mesh | 24 | 2021-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1538 | y | ranked | 1436 | 0.6 |
| trial_pasc_D000077559 | popularity_mesh | 36 | 2020-12-01 | 2023-12-01 | 2024-08-31 | 2023-12-01 | 1554 | y | ranked | 1444 | 0.6 |
| trial_pasc_D000069450 | popularity_transfer_mesh | 6 | 2023-07-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1277 | y | absent | - | 1.2 |
| trial_pasc_D000069450 | popularity_transfer_mesh | 12 | 2023-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1284 | y | absent | - | 2.0 |
| trial_pasc_D000069450 | popularity_transfer_mesh | 24 | 2022-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1315 | y | ranked | 1234 | 1.0 |
| trial_pasc_D000069450 | popularity_transfer_mesh | 36 | 2021-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1327 | y | ranked | 1248 | 0.9 |
| trial_pasc_D000069450 | abc_transfer_mesh | 6 | 2023-07-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1178 | y | absent | - | 3.2 |
| trial_pasc_D000069450 | abc_transfer_mesh | 12 | 2023-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1192 | y | absent | - | 4.9 |
| trial_pasc_D000069450 | abc_transfer_mesh | 24 | 2022-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1259 | y | ranked | 499 | 2.7 |
| trial_pasc_D000069450 | abc_transfer_mesh | 36 | 2021-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1315 | y | ranked | 657 | 5.3 |
| trial_pasc_D000069450 | dwpc_transfer_mesh | 6 | 2023-07-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1283 | y | absent | - | 6.0 |
| trial_pasc_D000069450 | dwpc_transfer_mesh | 12 | 2023-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1291 | y | absent | - | 5.0 |
| trial_pasc_D000069450 | dwpc_transfer_mesh | 24 | 2022-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1351 | y | ranked | 452 | 3.4 |
| trial_pasc_D000069450 | dwpc_transfer_mesh | 36 | 2021-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1401 | y | ranked | 599 | 2.3 |
| trial_pasc_D000069450 | popularity_mesh | 6 | 2023-07-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1501 | y | absent | - | 0.5 |
| trial_pasc_D000069450 | popularity_mesh | 12 | 2023-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1537 | y | absent | - | 0.7 |
| trial_pasc_D000069450 | popularity_mesh | 24 | 2022-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1584 | y | ranked | 841 | 0.5 |
| trial_pasc_D000069450 | popularity_mesh | 36 | 2021-01-26 | 2024-01-26 | 2025-08-28 | 2024-01-26 | 1646 | y | ranked | 960 | 0.5 |
| trial_pasc_D015118 | popularity_transfer_mesh | 6 | 2023-12-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1253 | y | known | - | 1.4 |
| trial_pasc_D015118 | popularity_transfer_mesh | 12 | 2023-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1277 | y | absent | - | 1.2 |
| trial_pasc_D015118 | popularity_transfer_mesh | 24 | 2022-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1299 | y | absent | - | 1.0 |
| trial_pasc_D015118 | popularity_transfer_mesh | 36 | 2021-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1325 | y | absent | - | 1.0 |
| trial_pasc_D015118 | abc_transfer_mesh | 6 | 2023-12-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1165 | y | known | - | 3.0 |
| trial_pasc_D015118 | abc_transfer_mesh | 12 | 2023-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1181 | y | absent | - | 2.8 |
| trial_pasc_D015118 | abc_transfer_mesh | 24 | 2022-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1210 | y | absent | - | 2.3 |
| trial_pasc_D015118 | abc_transfer_mesh | 36 | 2021-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1290 | y | absent | - | 2.0 |
| trial_pasc_D015118 | dwpc_transfer_mesh | 6 | 2023-12-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1261 | y | known | - | 2.0 |
| trial_pasc_D015118 | dwpc_transfer_mesh | 12 | 2023-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1283 | y | absent | - | 1.8 |
| trial_pasc_D015118 | dwpc_transfer_mesh | 24 | 2022-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1324 | y | absent | - | 2.9 |
| trial_pasc_D015118 | dwpc_transfer_mesh | 36 | 2021-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1380 | y | absent | - | 2.4 |
| trial_pasc_D015118 | popularity_mesh | 6 | 2023-12-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1463 | y | known | - | 0.5 |
| trial_pasc_D015118 | popularity_mesh | 12 | 2023-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1508 | y | absent | - | 0.5 |
| trial_pasc_D015118 | popularity_mesh | 24 | 2022-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1534 | y | absent | - | 0.5 |
| trial_pasc_D015118 | popularity_mesh | 36 | 2021-06-01 | 2024-06-01 | 2023-08-10 | 2024-06-01 | 1596 | y | absent | - | 0.5 |
| trial_pasc_D011729 | popularity_transfer_mesh | 6 | 2024-03-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1251 | y | known | - | 1.1 |
| trial_pasc_D011729 | popularity_transfer_mesh | 12 | 2023-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1267 | y | known | - | 1.1 |
| trial_pasc_D011729 | popularity_transfer_mesh | 24 | 2022-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1288 | y | known | - | 1.2 |
| trial_pasc_D011729 | popularity_transfer_mesh | 36 | 2021-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1332 | y | known | - | 1.0 |
| trial_pasc_D011729 | abc_transfer_mesh | 6 | 2024-03-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1152 | y | known | - | 3.0 |
| trial_pasc_D011729 | abc_transfer_mesh | 12 | 2023-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1173 | y | known | - | 2.7 |
| trial_pasc_D011729 | abc_transfer_mesh | 24 | 2022-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1198 | y | known | - | 3.4 |
| trial_pasc_D011729 | abc_transfer_mesh | 36 | 2021-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1296 | y | known | - | 2.1 |
| trial_pasc_D011729 | dwpc_transfer_mesh | 6 | 2024-03-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1248 | y | known | - | 3.2 |
| trial_pasc_D011729 | dwpc_transfer_mesh | 12 | 2023-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1274 | y | known | - | 3.1 |
| trial_pasc_D011729 | dwpc_transfer_mesh | 24 | 2022-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1307 | y | known | - | 1.9 |
| trial_pasc_D011729 | dwpc_transfer_mesh | 36 | 2021-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1412 | y | known | - | 2.4 |
| trial_pasc_D011729 | popularity_mesh | 6 | 2024-03-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1477 | y | known | - | 0.5 |
| trial_pasc_D011729 | popularity_mesh | 12 | 2023-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1485 | y | known | - | 0.5 |
| trial_pasc_D011729 | popularity_mesh | 24 | 2022-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1504 | y | known | - | 0.5 |
| trial_pasc_D011729 | popularity_mesh | 36 | 2021-09-10 | 2024-09-10 | 2021-07-21 | 2024-09-10 | 1571 | y | known | - | 0.4 |
| trial_pasc_D000068698 | popularity_transfer_mesh | 6 | 2024-04-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1241 | y | ranked | 26 | 1.1 |
| trial_pasc_D000068698 | popularity_transfer_mesh | 12 | 2023-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1265 | y | ranked | 33 | 1.2 |
| trial_pasc_D000068698 | popularity_transfer_mesh | 24 | 2022-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1285 | y | ranked | 53 | 1.0 |
| trial_pasc_D000068698 | popularity_transfer_mesh | 36 | 2021-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1322 | y | ranked | 121 | 1.0 |
| trial_pasc_D000068698 | abc_transfer_mesh | 6 | 2024-04-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1139 | y | ranked | 40 | 2.8 |
| trial_pasc_D000068698 | abc_transfer_mesh | 12 | 2023-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1170 | y | ranked | 46 | 2.6 |
| trial_pasc_D000068698 | abc_transfer_mesh | 24 | 2022-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1190 | y | ranked | 58 | 2.4 |
| trial_pasc_D000068698 | abc_transfer_mesh | 36 | 2021-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1288 | y | ranked | 94 | 2.2 |
| trial_pasc_D000068698 | dwpc_transfer_mesh | 6 | 2024-04-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1233 | y | ranked | 50 | 3.1 |
| trial_pasc_D000068698 | dwpc_transfer_mesh | 12 | 2023-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1269 | y | ranked | 48 | 2.9 |
| trial_pasc_D000068698 | dwpc_transfer_mesh | 24 | 2022-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1295 | y | ranked | 61 | 2.9 |
| trial_pasc_D000068698 | dwpc_transfer_mesh | 36 | 2021-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1400 | y | ranked | 73 | 2.5 |
| trial_pasc_D000068698 | popularity_mesh | 6 | 2024-04-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1467 | y | ranked | 50 | 0.5 |
| trial_pasc_D000068698 | popularity_mesh | 12 | 2023-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1480 | y | ranked | 61 | 0.5 |
| trial_pasc_D000068698 | popularity_mesh | 24 | 2022-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1492 | y | ranked | 82 | 0.4 |
| trial_pasc_D000068698 | popularity_mesh | 36 | 2021-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 1556 | y | ranked | 155 | 0.4 |
| trial_pasc_D003078 | popularity_transfer_mesh | 6 | 2024-08-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1235 | y | known | - | 1.0 |
| trial_pasc_D003078 | popularity_transfer_mesh | 12 | 2024-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1253 | y | known | - | 1.0 |
| trial_pasc_D003078 | popularity_transfer_mesh | 24 | 2023-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1277 | y | known | - | 0.9 |
| trial_pasc_D003078 | popularity_transfer_mesh | 36 | 2022-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1315 | y | known | - | 0.9 |
| trial_pasc_D003078 | abc_transfer_mesh | 6 | 2024-08-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1132 | y | known | - | 2.7 |
| trial_pasc_D003078 | abc_transfer_mesh | 12 | 2024-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1150 | y | known | - | 2.7 |
| trial_pasc_D003078 | abc_transfer_mesh | 24 | 2023-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1169 | y | known | - | 2.3 |
| trial_pasc_D003078 | abc_transfer_mesh | 36 | 2022-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1251 | y | known | - | 2.0 |
| trial_pasc_D003078 | dwpc_transfer_mesh | 6 | 2024-08-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1239 | y | known | - | 3.4 |
| trial_pasc_D003078 | dwpc_transfer_mesh | 12 | 2024-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1251 | y | known | - | 3.5 |
| trial_pasc_D003078 | dwpc_transfer_mesh | 24 | 2023-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1280 | y | known | - | 3.0 |
| trial_pasc_D003078 | dwpc_transfer_mesh | 36 | 2022-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1341 | y | known | - | 2.8 |
| trial_pasc_D003078 | popularity_mesh | 6 | 2024-08-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1454 | y | known | - | 0.5 |
| trial_pasc_D003078 | popularity_mesh | 12 | 2024-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1480 | y | known | - | 0.5 |
| trial_pasc_D003078 | popularity_mesh | 24 | 2023-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1527 | y | known | - | 0.4 |
| trial_pasc_D003078 | popularity_mesh | 36 | 2022-02-17 | 2025-02-17 | 2021-12-01 | 2025-02-17 | 1568 | y | known | - | 0.5 |
| trial_pasc_D011241 | popularity_transfer_mesh | 6 | 2024-09-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1235 | y | known | - | 1.1 |
| trial_pasc_D011241 | popularity_transfer_mesh | 12 | 2024-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1251 | y | known | - | 1.0 |
| trial_pasc_D011241 | popularity_transfer_mesh | 24 | 2023-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1277 | y | known | - | 1.0 |
| trial_pasc_D011241 | popularity_transfer_mesh | 36 | 2022-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1315 | y | known | - | 0.9 |
| trial_pasc_D011241 | abc_transfer_mesh | 6 | 2024-09-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1132 | y | known | - | 2.8 |
| trial_pasc_D011241 | abc_transfer_mesh | 12 | 2024-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1150 | y | known | - | 2.5 |
| trial_pasc_D011241 | abc_transfer_mesh | 24 | 2023-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1173 | y | known | - | 2.5 |
| trial_pasc_D011241 | abc_transfer_mesh | 36 | 2022-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1235 | y | known | - | 2.1 |
| trial_pasc_D011241 | dwpc_transfer_mesh | 6 | 2024-09-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1240 | y | known | - | 3.7 |
| trial_pasc_D011241 | dwpc_transfer_mesh | 12 | 2024-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1248 | y | known | - | 3.2 |
| trial_pasc_D011241 | dwpc_transfer_mesh | 24 | 2023-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1280 | y | known | - | 3.0 |
| trial_pasc_D011241 | dwpc_transfer_mesh | 36 | 2022-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1335 | y | known | - | 2.8 |
| trial_pasc_D011241 | popularity_mesh | 6 | 2024-09-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1453 | y | known | - | 0.5 |
| trial_pasc_D011241 | popularity_mesh | 12 | 2024-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1477 | y | known | - | 0.5 |
| trial_pasc_D011241 | popularity_mesh | 24 | 2023-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1522 | y | known | - | 0.5 |
| trial_pasc_D011241 | popularity_mesh | 36 | 2022-03-01 | 2025-03-01 | 2020-10-02 | 2025-03-01 | 1561 | y | known | - | 0.6 |
| trial_pasc_D019819 | popularity_transfer_mesh | 6 | 2024-09-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1235 | y | known | - | 1.1 |
| trial_pasc_D019819 | popularity_transfer_mesh | 12 | 2024-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1251 | y | known | - | 1.1 |
| trial_pasc_D019819 | popularity_transfer_mesh | 24 | 2023-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1277 | y | known | - | 1.0 |
| trial_pasc_D019819 | popularity_transfer_mesh | 36 | 2022-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1315 | y | absent | - | 0.9 |
| trial_pasc_D019819 | abc_transfer_mesh | 6 | 2024-09-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1132 | y | known | - | 2.9 |
| trial_pasc_D019819 | abc_transfer_mesh | 12 | 2024-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1150 | y | known | - | 2.5 |
| trial_pasc_D019819 | abc_transfer_mesh | 24 | 2023-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1173 | y | known | - | 2.6 |
| trial_pasc_D019819 | abc_transfer_mesh | 36 | 2022-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1235 | y | absent | - | 1.1 |
| trial_pasc_D019819 | dwpc_transfer_mesh | 6 | 2024-09-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1240 | y | known | - | 2.1 |
| trial_pasc_D019819 | dwpc_transfer_mesh | 12 | 2024-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1248 | y | known | - | 3.4 |
| trial_pasc_D019819 | dwpc_transfer_mesh | 24 | 2023-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1280 | y | known | - | 3.2 |
| trial_pasc_D019819 | dwpc_transfer_mesh | 36 | 2022-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1335 | y | absent | - | 2.8 |
| trial_pasc_D019819 | popularity_mesh | 6 | 2024-09-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1453 | y | known | - | 0.5 |
| trial_pasc_D019819 | popularity_mesh | 12 | 2024-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1477 | y | known | - | 0.5 |
| trial_pasc_D019819 | popularity_mesh | 24 | 2023-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1522 | y | known | - | 0.5 |
| trial_pasc_D019819 | popularity_mesh | 36 | 2022-03-01 | 2025-03-01 | 2022-04-07 | 2025-03-01 | 1561 | y | absent | - | 0.5 |
| trial_pasc_D007649 | popularity_transfer_mesh | 6 | 2024-10-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1233 | y | absent | - | 1.2 |
| trial_pasc_D007649 | popularity_transfer_mesh | 12 | 2024-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1241 | y | absent | - | 1.3 |
| trial_pasc_D007649 | popularity_transfer_mesh | 24 | 2023-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1279 | y | ranked | 18 | 1.2 |
| trial_pasc_D007649 | popularity_transfer_mesh | 36 | 2022-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1314 | y | ranked | 24 | 1.0 |
| trial_pasc_D007649 | abc_transfer_mesh | 6 | 2024-10-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1153 | y | absent | - | 3.0 |
| trial_pasc_D007649 | abc_transfer_mesh | 12 | 2024-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1142 | y | absent | - | 2.7 |
| trial_pasc_D007649 | abc_transfer_mesh | 24 | 2023-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1177 | y | ranked | 56 | 2.5 |
| trial_pasc_D007649 | abc_transfer_mesh | 36 | 2022-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1236 | y | ranked | 109 | 2.4 |
| trial_pasc_D007649 | dwpc_transfer_mesh | 6 | 2024-10-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1250 | y | absent | - | 3.0 |
| trial_pasc_D007649 | dwpc_transfer_mesh | 12 | 2024-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1236 | y | absent | - | 2.1 |
| trial_pasc_D007649 | dwpc_transfer_mesh | 24 | 2023-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1279 | y | ranked | 87 | 2.9 |
| trial_pasc_D007649 | dwpc_transfer_mesh | 36 | 2022-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1337 | y | ranked | 162 | 2.6 |
| trial_pasc_D007649 | popularity_mesh | 6 | 2024-10-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1451 | y | absent | - | 0.5 |
| trial_pasc_D007649 | popularity_mesh | 12 | 2024-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1467 | y | absent | - | 0.6 |
| trial_pasc_D007649 | popularity_mesh | 24 | 2023-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1519 | y | ranked | 55 | 0.6 |
| trial_pasc_D007649 | popularity_mesh | 36 | 2022-04-28 | 2025-04-28 | 2025-07-03 | 2025-04-28 | 1555 | y | ranked | 86 | 0.5 |
| trial_pasc_D003401 | popularity_transfer_mesh | 6 | 2025-01-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1225 | y | known | - | 1.1 |
| trial_pasc_D003401 | popularity_transfer_mesh | 12 | 2024-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1237 | y | known | - | 1.6 |
| trial_pasc_D003401 | popularity_transfer_mesh | 24 | 2023-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1277 | y | known | - | 1.1 |
| trial_pasc_D003401 | popularity_transfer_mesh | 36 | 2022-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1298 | y | absent | - | 1.2 |
| trial_pasc_D003401 | abc_transfer_mesh | 6 | 2025-01-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1122 | y | known | - | 2.9 |
| trial_pasc_D003401 | abc_transfer_mesh | 12 | 2024-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1135 | y | known | - | 2.9 |
| trial_pasc_D003401 | abc_transfer_mesh | 24 | 2023-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1179 | y | known | - | 2.5 |
| trial_pasc_D003401 | abc_transfer_mesh | 36 | 2022-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1209 | y | absent | - | 2.3 |
| trial_pasc_D003401 | dwpc_transfer_mesh | 6 | 2025-01-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1227 | y | known | - | 3.4 |
| trial_pasc_D003401 | dwpc_transfer_mesh | 12 | 2024-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1239 | y | known | - | 3.2 |
| trial_pasc_D003401 | dwpc_transfer_mesh | 24 | 2023-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1283 | y | known | - | 3.7 |
| trial_pasc_D003401 | dwpc_transfer_mesh | 36 | 2022-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1323 | y | absent | - | 2.8 |
| trial_pasc_D003401 | popularity_mesh | 6 | 2025-01-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1456 | y | known | - | 0.6 |
| trial_pasc_D003401 | popularity_mesh | 12 | 2024-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1458 | y | known | - | 0.5 |
| trial_pasc_D003401 | popularity_mesh | 24 | 2023-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1501 | y | known | - | 0.5 |
| trial_pasc_D003401 | popularity_mesh | 36 | 2022-07-02 | 2025-07-02 | 2023-07-01 | 2025-07-02 | 1528 | y | absent | - | 0.6 |
| trial_pasc_D000068258 | popularity_transfer_mesh | 6 | 2025-04-01 | 2025-10-01 | - | 2025-10-01 | 1213 | y | ranked | 105 | 1.3 |
| trial_pasc_D000068258 | popularity_transfer_mesh | 12 | 2024-10-01 | 2025-10-01 | - | 2025-10-01 | 1233 | y | ranked | 126 | 1.2 |
| trial_pasc_D000068258 | popularity_transfer_mesh | 24 | 2023-10-01 | 2025-10-01 | - | 2025-10-01 | 1265 | y | ranked | 140 | 1.1 |
| trial_pasc_D000068258 | popularity_transfer_mesh | 36 | 2022-10-01 | 2025-10-01 | - | 2025-10-01 | 1285 | y | ranked | 159 | 1.0 |
| trial_pasc_D000068258 | abc_transfer_mesh | 6 | 2025-04-01 | 2025-10-01 | - | 2025-10-01 | 1133 | y | ranked | 284 | 3.3 |
| trial_pasc_D000068258 | abc_transfer_mesh | 12 | 2024-10-01 | 2025-10-01 | - | 2025-10-01 | 1152 | y | ranked | 302 | 3.3 |
| trial_pasc_D000068258 | abc_transfer_mesh | 24 | 2023-10-01 | 2025-10-01 | - | 2025-10-01 | 1170 | y | ranked | 410 | 2.6 |
| trial_pasc_D000068258 | abc_transfer_mesh | 36 | 2022-10-01 | 2025-10-01 | - | 2025-10-01 | 1190 | y | ranked | 414 | 2.4 |
| trial_pasc_D000068258 | dwpc_transfer_mesh | 6 | 2025-04-01 | 2025-10-01 | - | 2025-10-01 | 1229 | y | ranked | 435 | 3.5 |
| trial_pasc_D000068258 | dwpc_transfer_mesh | 12 | 2024-10-01 | 2025-10-01 | - | 2025-10-01 | 1250 | y | ranked | 446 | 3.2 |
| trial_pasc_D000068258 | dwpc_transfer_mesh | 24 | 2023-10-01 | 2025-10-01 | - | 2025-10-01 | 1269 | y | ranked | 610 | 3.3 |
| trial_pasc_D000068258 | dwpc_transfer_mesh | 36 | 2022-10-01 | 2025-10-01 | - | 2025-10-01 | 1295 | y | ranked | 654 | 3.0 |
| trial_pasc_D000068258 | popularity_mesh | 6 | 2025-04-01 | 2025-10-01 | - | 2025-10-01 | 1444 | y | ranked | 94 | 0.5 |
| trial_pasc_D000068258 | popularity_mesh | 12 | 2024-10-01 | 2025-10-01 | - | 2025-10-01 | 1451 | y | ranked | 118 | 0.5 |
| trial_pasc_D000068258 | popularity_mesh | 24 | 2023-10-01 | 2025-10-01 | - | 2025-10-01 | 1480 | y | ranked | 142 | 0.5 |
| trial_pasc_D000068258 | popularity_mesh | 36 | 2022-10-01 | 2025-10-01 | - | 2025-10-01 | 1492 | y | ranked | 186 | 0.5 |
| trial_pasc_D000098860 | popularity_transfer_mesh | 6 | 2025-04-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1213 | y | known | - | 1.3 |
| trial_pasc_D000098860 | popularity_transfer_mesh | 12 | 2024-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1233 | y | known | - | 1.2 |
| trial_pasc_D000098860 | popularity_transfer_mesh | 24 | 2023-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1265 | y | known | - | 1.0 |
| trial_pasc_D000098860 | popularity_transfer_mesh | 36 | 2022-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1285 | y | known | - | 1.1 |
| trial_pasc_D000098860 | abc_transfer_mesh | 6 | 2025-04-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1133 | y | known | - | 2.9 |
| trial_pasc_D000098860 | abc_transfer_mesh | 12 | 2024-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1153 | y | known | - | 3.1 |
| trial_pasc_D000098860 | abc_transfer_mesh | 24 | 2023-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1175 | y | known | - | 2.8 |
| trial_pasc_D000098860 | abc_transfer_mesh | 36 | 2022-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1185 | y | known | 944 | 2.5 |
| trial_pasc_D000098860 | dwpc_transfer_mesh | 6 | 2025-04-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1229 | y | known | - | 3.5 |
| trial_pasc_D000098860 | dwpc_transfer_mesh | 12 | 2024-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1250 | y | known | - | 3.4 |
| trial_pasc_D000098860 | dwpc_transfer_mesh | 24 | 2023-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1273 | y | known | - | 3.3 |
| trial_pasc_D000098860 | dwpc_transfer_mesh | 36 | 2022-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1302 | y | known | 741 | 2.9 |
| trial_pasc_D000098860 | popularity_mesh | 6 | 2025-04-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1444 | y | known | - | 0.5 |
| trial_pasc_D000098860 | popularity_mesh | 12 | 2024-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1451 | y | known | - | 0.5 |
| trial_pasc_D000098860 | popularity_mesh | 24 | 2023-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1480 | y | known | - | 0.5 |
| trial_pasc_D000098860 | popularity_mesh | 36 | 2022-10-28 | 2025-10-30 | 2022-10-13 | 2025-10-30 | 1492 | y | known | - | 0.5 |
| trial_pasc_D059648 | popularity_transfer_mesh | 6 | 2025-09-10 | 2026-03-10 | - | 2026-03-10 | 1203 | y | absent | - | 1.2 |
| trial_pasc_D059648 | popularity_transfer_mesh | 12 | 2025-03-10 | 2026-03-10 | - | 2026-03-10 | 1213 | y | absent | - | 1.3 |
| trial_pasc_D059648 | popularity_transfer_mesh | 24 | 2024-03-10 | 2026-03-10 | - | 2026-03-10 | 1251 | y | absent | - | 1.2 |
| trial_pasc_D059648 | popularity_transfer_mesh | 36 | 2023-03-10 | 2026-03-10 | - | 2026-03-10 | 1277 | y | absent | - | 1.2 |
| trial_pasc_D059648 | abc_transfer_mesh | 6 | 2025-09-10 | 2026-03-10 | - | 2026-03-10 | 1121 | y | absent | - | 3.1 |
| trial_pasc_D059648 | abc_transfer_mesh | 12 | 2025-03-10 | 2026-03-10 | - | 2026-03-10 | 1133 | y | absent | - | 3.4 |
| trial_pasc_D059648 | abc_transfer_mesh | 24 | 2024-03-10 | 2026-03-10 | - | 2026-03-10 | 1152 | y | absent | - | 3.1 |
| trial_pasc_D059648 | abc_transfer_mesh | 36 | 2023-03-10 | 2026-03-10 | - | 2026-03-10 | 1174 | y | absent | - | 2.7 |
| trial_pasc_D059648 | dwpc_transfer_mesh | 6 | 2025-09-10 | 2026-03-10 | - | 2026-03-10 | 1218 | y | absent | - | 3.6 |
| trial_pasc_D059648 | dwpc_transfer_mesh | 12 | 2025-03-10 | 2026-03-10 | - | 2026-03-10 | 1231 | y | absent | - | 3.0 |
| trial_pasc_D059648 | dwpc_transfer_mesh | 24 | 2024-03-10 | 2026-03-10 | - | 2026-03-10 | 1248 | y | absent | - | 3.3 |
| trial_pasc_D059648 | dwpc_transfer_mesh | 36 | 2023-03-10 | 2026-03-10 | - | 2026-03-10 | 1280 | y | absent | - | 2.8 |
| trial_pasc_D059648 | popularity_mesh | 6 | 2025-09-10 | 2026-03-10 | - | 2026-03-10 | 1427 | y | absent | - | 0.6 |
| trial_pasc_D059648 | popularity_mesh | 12 | 2025-03-10 | 2026-03-10 | - | 2026-03-10 | 1444 | y | absent | - | 0.6 |
| trial_pasc_D059648 | popularity_mesh | 24 | 2024-03-10 | 2026-03-10 | - | 2026-03-10 | 1477 | y | absent | - | 0.6 |
| trial_pasc_D059648 | popularity_mesh | 36 | 2023-03-10 | 2026-03-10 | - | 2026-03-10 | 1522 | y | absent | - | 0.5 |
| trial_pasc_D008012 | popularity_transfer_mesh | 6 | 2025-11-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1197 | y | known | - | 1.2 |
| trial_pasc_D008012 | popularity_transfer_mesh | 12 | 2025-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1212 | y | known | - | 1.3 |
| trial_pasc_D008012 | popularity_transfer_mesh | 24 | 2024-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1241 | y | ranked | 6 | 1.2 |
| trial_pasc_D008012 | popularity_transfer_mesh | 36 | 2023-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1274 | y | ranked | 6 | 1.0 |
| trial_pasc_D008012 | abc_transfer_mesh | 6 | 2025-11-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1117 | y | known | - | 3.1 |
| trial_pasc_D008012 | abc_transfer_mesh | 12 | 2025-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1131 | y | known | - | 3.2 |
| trial_pasc_D008012 | abc_transfer_mesh | 24 | 2024-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1143 | y | ranked | 14 | 2.9 |
| trial_pasc_D008012 | abc_transfer_mesh | 36 | 2023-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1175 | y | ranked | 18 | 2.7 |
| trial_pasc_D008012 | dwpc_transfer_mesh | 6 | 2025-11-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1215 | y | known | - | 3.8 |
| trial_pasc_D008012 | dwpc_transfer_mesh | 12 | 2025-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1227 | y | known | - | 3.0 |
| trial_pasc_D008012 | dwpc_transfer_mesh | 24 | 2024-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1239 | y | ranked | 11 | 3.2 |
| trial_pasc_D008012 | dwpc_transfer_mesh | 36 | 2023-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1276 | y | ranked | 9 | 4.1 |
| trial_pasc_D008012 | popularity_mesh | 6 | 2025-11-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1420 | y | known | - | 0.6 |
| trial_pasc_D008012 | popularity_mesh | 12 | 2025-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1442 | y | known | - | 0.6 |
| trial_pasc_D008012 | popularity_mesh | 24 | 2024-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1466 | y | ranked | 20 | 0.6 |
| trial_pasc_D008012 | popularity_mesh | 36 | 2023-05-15 | 2026-05-15 | 2024-06-22 | 2026-05-15 | 1511 | y | ranked | 24 | 0.5 |
| trial_pasc_D002331 | popularity_transfer_mesh | 6 | 2025-11-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1197 | y | known | - | 1.2 |
| trial_pasc_D002331 | popularity_transfer_mesh | 12 | 2025-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1212 | y | known | - | 1.2 |
| trial_pasc_D002331 | popularity_transfer_mesh | 24 | 2024-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1241 | y | known | - | 1.2 |
| trial_pasc_D002331 | popularity_transfer_mesh | 36 | 2023-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1274 | y | absent | - | 1.2 |
| trial_pasc_D002331 | abc_transfer_mesh | 6 | 2025-11-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1117 | y | known | - | 3.0 |
| trial_pasc_D002331 | abc_transfer_mesh | 12 | 2025-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1131 | y | known | - | 2.8 |
| trial_pasc_D002331 | abc_transfer_mesh | 24 | 2024-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1143 | y | known | - | 2.8 |
| trial_pasc_D002331 | abc_transfer_mesh | 36 | 2023-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1175 | y | absent | - | 2.5 |
| trial_pasc_D002331 | dwpc_transfer_mesh | 6 | 2025-11-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1215 | y | known | - | 3.5 |
| trial_pasc_D002331 | dwpc_transfer_mesh | 12 | 2025-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1227 | y | known | - | 2.8 |
| trial_pasc_D002331 | dwpc_transfer_mesh | 24 | 2024-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1239 | y | known | - | 3.5 |
| trial_pasc_D002331 | dwpc_transfer_mesh | 36 | 2023-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1276 | y | absent | - | 3.4 |
| trial_pasc_D002331 | popularity_mesh | 6 | 2025-11-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1420 | y | known | - | 0.5 |
| trial_pasc_D002331 | popularity_mesh | 12 | 2025-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1442 | y | known | - | 0.5 |
| trial_pasc_D002331 | popularity_mesh | 24 | 2024-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1466 | y | known | - | 0.5 |
| trial_pasc_D002331 | popularity_mesh | 36 | 2023-05-15 | 2026-05-15 | 2023-06-19 | 2026-05-15 | 1511 | y | absent | - | 0.5 |
| trial_pasc_D000068180 | popularity_transfer_mesh | 6 | 2026-04-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1186 | y | known | - | 1.3 |
| trial_pasc_D000068180 | popularity_transfer_mesh | 12 | 2025-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1200 | y | known | - | 1.3 |
| trial_pasc_D000068180 | popularity_transfer_mesh | 24 | 2024-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1233 | y | ranked | 210 | 1.2 |
| trial_pasc_D000068180 | popularity_transfer_mesh | 36 | 2023-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1265 | y | ranked | 307 | 1.1 |
| trial_pasc_D000068180 | abc_transfer_mesh | 6 | 2026-04-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1097 | y | known | - | 3.1 |
| trial_pasc_D000068180 | abc_transfer_mesh | 12 | 2025-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1116 | y | known | - | 3.2 |
| trial_pasc_D000068180 | abc_transfer_mesh | 24 | 2024-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1152 | y | ranked | 561 | 3.5 |
| trial_pasc_D000068180 | abc_transfer_mesh | 36 | 2023-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1170 | y | ranked | 584 | 3.3 |
| trial_pasc_D000068180 | dwpc_transfer_mesh | 6 | 2026-04-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1201 | y | known | - | 3.6 |
| trial_pasc_D000068180 | dwpc_transfer_mesh | 12 | 2025-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1216 | y | known | - | 2.9 |
| trial_pasc_D000068180 | dwpc_transfer_mesh | 24 | 2024-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1250 | y | ranked | 636 | 3.6 |
| trial_pasc_D000068180 | dwpc_transfer_mesh | 36 | 2023-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1269 | y | ranked | 632 | 3.1 |
| trial_pasc_D000068180 | popularity_mesh | 6 | 2026-04-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1417 | y | known | - | 0.7 |
| trial_pasc_D000068180 | popularity_mesh | 12 | 2025-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1424 | y | known | - | 0.6 |
| trial_pasc_D000068180 | popularity_mesh | 24 | 2024-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1451 | y | ranked | 380 | 0.5 |
| trial_pasc_D000068180 | popularity_mesh | 36 | 2023-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 1480 | y | ranked | 412 | 0.5 |
