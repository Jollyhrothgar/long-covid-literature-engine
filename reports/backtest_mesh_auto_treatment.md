# Backtest 2026-09-08T19:52:13Z

methods: popularity_mesh, popularity_transfer_mesh, abc_transfer_mesh, dwpc_transfer_mesh; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_mesh@6m | 40 | 0.0708 | 5 | 6 | 6 | 1000000000 |
| abc_transfer_mesh@12m | 40 | 0.0499 | 4 | 6 | 6 | 1000000000 |
| abc_transfer_mesh@24m | 40 | 0.0192 | 2 | 6 | 6 | 1000000000 |
| dwpc_transfer_mesh@6m | 40 | 0.076 | 5 | 5 | 6 | 1000000000 |
| dwpc_transfer_mesh@12m | 40 | 0.0167 | 2 | 3 | 6 | 1000000000 |
| dwpc_transfer_mesh@24m | 40 | 0.0195 | 2 | 5 | 6 | 1000000000 |
| popularity_mesh@6m | 40 | 0.0346 | 3 | 5 | 5 | 1000000000 |
| popularity_mesh@12m | 40 | 0.0313 | 2 | 4 | 5 | 1000000000 |
| popularity_mesh@24m | 40 | 0.0087 | 1 | 4 | 5 | 1000000000 |
| popularity_transfer_mesh@6m | 40 | 0.0673 | 4 | 5 | 6 | 1000000000 |
| popularity_transfer_mesh@12m | 40 | 0.0311 | 3 | 5 | 6 | 1000000000 |
| popularity_transfer_mesh@24m | 40 | 0.0176 | 2 | 5 | 6 | 1000000000 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_mesh@6m | 40 | 0.0708 | 5 | 6 | 6 | 1000000000 |
| abc_transfer_mesh@12m | 40 | 0.0499 | 4 | 6 | 6 | 1000000000 |
| abc_transfer_mesh@24m | 40 | 0.0192 | 2 | 6 | 6 | 1000000000 |
| dwpc_transfer_mesh@6m | 40 | 0.076 | 5 | 5 | 6 | 1000000000 |
| dwpc_transfer_mesh@12m | 40 | 0.0167 | 2 | 3 | 6 | 1000000000 |
| dwpc_transfer_mesh@24m | 40 | 0.0195 | 2 | 5 | 6 | 1000000000 |
| popularity_mesh@6m | 40 | 0.0346 | 3 | 5 | 5 | 1000000000 |
| popularity_mesh@12m | 40 | 0.0313 | 2 | 4 | 5 | 1000000000 |
| popularity_mesh@24m | 40 | 0.0087 | 1 | 4 | 5 | 1000000000 |
| popularity_transfer_mesh@6m | 40 | 0.0673 | 4 | 5 | 6 | 1000000000 |
| popularity_transfer_mesh@12m | 40 | 0.0311 | 3 | 5 | 6 | 1000000000 |
| popularity_transfer_mesh@24m | 40 | 0.0176 | 2 | 5 | 6 | 1000000000 |

## Lead time (largest offset with rank <= 50)

| tag | popularity_mesh | popularity_transfer_mesh | abc_transfer_mesh | dwpc_transfer_mesh |
|---|---|---|---|---|
| auto_pasc_D019438 | - | 12 | 12 | 12 |
| auto_pasc_D035683 | - | - | - | - |
| auto_pasc_D000911 | 24 | 24 | 24 | 24 |
| auto_pasc_D014815 | - | - | - | - |
| auto_pasc_D011392 | - | - | - | - |
| auto_pasc_D012333 | - | - | - | - |
| auto_pasc_D009570 | - | - | - | - |
| auto_pasc_D000086462 | - | - | - | - |
| auto_pasc_D004338 | - | - | - | - |
| auto_pasc_D006854 | 24 | 24 | 24 | 24 |
| auto_pasc_D007252 | - | - | - | - |
| auto_pasc_D010455 | - | - | - | - |
| auto_pasc_D009569 | 24 | 24 | 24 | 24 |
| auto_pasc_D010750 | - | - | - | - |
| auto_pasc_D053583 | - | - | - | - |
| auto_pasc_D000071199 | - | - | - | - |
| auto_pasc_D000956 | - | - | - | - |
| auto_pasc_D000086782 | - | - | - | - |
| auto_pasc_D000935 | - | - | - | - |
| auto_pasc_D000928 | - | - | - | - |
| auto_pasc_D005947 | 6 | - | 24 | 24 |
| auto_pasc_D006442 | - | - | - | - |
| auto_pasc_D008070 | - | - | - | - |
| auto_pasc_D001798 | - | - | - | - |
| auto_pasc_D005340 | - | - | - | - |
| auto_pasc_D000090983 | - | - | - | - |
| auto_pasc_D000090985 | - | - | - | - |
| auto_pasc_D003562 | - | - | - | - |
| auto_pasc_D006898 | - | - | - | - |
| auto_pasc_D008055 | - | - | - | - |
| auto_pasc_D000577 | - | - | - | - |
| auto_pasc_D012313 | - | - | - | - |
| auto_pasc_D016753 | - | - | - | - |
| auto_pasc_D042461 | - | - | - | - |
| auto_pasc_D002118 | 24 | 24 | 24 | 12 |
| auto_pasc_D003165 | - | 24 | 24 | 24 |
| auto_pasc_D011480 | - | - | - | - |
| auto_pasc_D015164 | - | - | - | - |
| auto_pasc_D016328 | - | - | - | - |
| auto_pasc_D016875 | - | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| auto_pasc_D019438 | popularity_mesh | 6 | 2020-12-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1554 | y | ranked | 360 | 0.5 |
| auto_pasc_D019438 | popularity_mesh | 12 | 2020-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1603 | y | ranked | 403 | 0.5 |
| auto_pasc_D019438 | popularity_mesh | 24 | 2019-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1597 | y | ranked | 401 | 0.5 |
| auto_pasc_D019438 | popularity_transfer_mesh | 6 | 2020-12-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1323 | y | ranked | 4 | 1.0 |
| auto_pasc_D019438 | popularity_transfer_mesh | 12 | 2020-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1265 | y | ranked | 22 | 1.1 |
| auto_pasc_D019438 | popularity_transfer_mesh | 24 | 2019-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1205 | y | ranked | 245 | 0.8 |
| auto_pasc_D019438 | abc_transfer_mesh | 6 | 2020-12-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1360 | y | ranked | 5 | 3.7 |
| auto_pasc_D019438 | abc_transfer_mesh | 12 | 2020-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1280 | y | ranked | 46 | 2.4 |
| auto_pasc_D019438 | abc_transfer_mesh | 24 | 2019-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1177 | y | ranked | 560 | 1.5 |
| auto_pasc_D019438 | dwpc_transfer_mesh | 6 | 2020-12-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1448 | y | ranked | 1 | 1.5 |
| auto_pasc_D019438 | dwpc_transfer_mesh | 12 | 2020-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1378 | y | ranked | 4 | 1.4 |
| auto_pasc_D019438 | dwpc_transfer_mesh | 24 | 2019-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 1286 | y | ranked | 542 | 1.3 |
| auto_pasc_D035683 | popularity_mesh | 6 | 2020-12-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1554 | y | absent | - | 0.6 |
| auto_pasc_D035683 | popularity_mesh | 12 | 2020-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1603 | y | absent | - | 0.5 |
| auto_pasc_D035683 | popularity_mesh | 24 | 2019-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1597 | y | absent | - | 0.5 |
| auto_pasc_D035683 | popularity_transfer_mesh | 6 | 2020-12-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1323 | y | absent | - | 0.9 |
| auto_pasc_D035683 | popularity_transfer_mesh | 12 | 2020-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1265 | y | absent | - | 0.8 |
| auto_pasc_D035683 | popularity_transfer_mesh | 24 | 2019-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1205 | y | absent | - | 0.7 |
| auto_pasc_D035683 | abc_transfer_mesh | 6 | 2020-12-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1366 | y | absent | - | 3.2 |
| auto_pasc_D035683 | abc_transfer_mesh | 12 | 2020-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1290 | y | absent | - | 2.5 |
| auto_pasc_D035683 | abc_transfer_mesh | 24 | 2019-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1178 | y | absent | - | 1.4 |
| auto_pasc_D035683 | dwpc_transfer_mesh | 6 | 2020-12-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1458 | y | absent | - | 3.6 |
| auto_pasc_D035683 | dwpc_transfer_mesh | 12 | 2020-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1385 | y | absent | - | 2.8 |
| auto_pasc_D035683 | dwpc_transfer_mesh | 24 | 2019-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 1288 | y | absent | - | 1.3 |
| auto_pasc_D000911 | popularity_mesh | 6 | 2021-02-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1633 | y | ranked | 1 | 0.4 |
| auto_pasc_D000911 | popularity_mesh | 12 | 2020-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1576 | y | ranked | 1 | 0.5 |
| auto_pasc_D000911 | popularity_mesh | 24 | 2019-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1597 | y | ranked | 5 | 0.5 |
| auto_pasc_D000911 | popularity_transfer_mesh | 6 | 2021-02-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1326 | y | ranked | 1 | 1.0 |
| auto_pasc_D000911 | popularity_transfer_mesh | 12 | 2020-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1285 | y | ranked | 2 | 0.8 |
| auto_pasc_D000911 | popularity_transfer_mesh | 24 | 2019-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1208 | y | ranked | 5 | 0.8 |
| auto_pasc_D000911 | abc_transfer_mesh | 6 | 2021-02-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1298 | y | ranked | 1 | 2.1 |
| auto_pasc_D000911 | abc_transfer_mesh | 12 | 2020-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1318 | y | ranked | 1 | 2.5 |
| auto_pasc_D000911 | abc_transfer_mesh | 24 | 2019-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1176 | y | ranked | 5 | 1.7 |
| auto_pasc_D000911 | dwpc_transfer_mesh | 6 | 2021-02-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1385 | y | ranked | 3 | 2.2 |
| auto_pasc_D000911 | dwpc_transfer_mesh | 12 | 2020-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1409 | y | ranked | 28 | 2.9 |
| auto_pasc_D000911 | dwpc_transfer_mesh | 24 | 2019-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 1295 | y | ranked | 9 | 1.4 |
| auto_pasc_D014815 | popularity_mesh | 6 | 2020-12-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1554 | y | absent | - | 0.5 |
| auto_pasc_D014815 | popularity_mesh | 12 | 2020-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1603 | y | absent | - | 0.5 |
| auto_pasc_D014815 | popularity_mesh | 24 | 2019-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1597 | y | absent | - | 0.6 |
| auto_pasc_D014815 | popularity_transfer_mesh | 6 | 2020-12-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1323 | y | absent | - | 0.8 |
| auto_pasc_D014815 | popularity_transfer_mesh | 12 | 2020-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1265 | y | absent | - | 0.8 |
| auto_pasc_D014815 | popularity_transfer_mesh | 24 | 2019-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1205 | y | absent | - | 0.7 |
| auto_pasc_D014815 | abc_transfer_mesh | 6 | 2020-12-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1353 | y | absent | - | 3.3 |
| auto_pasc_D014815 | abc_transfer_mesh | 12 | 2020-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1268 | y | absent | - | 2.1 |
| auto_pasc_D014815 | abc_transfer_mesh | 24 | 2019-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1175 | y | absent | - | 1.6 |
| auto_pasc_D014815 | dwpc_transfer_mesh | 6 | 2020-12-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1443 | y | absent | - | 3.3 |
| auto_pasc_D014815 | dwpc_transfer_mesh | 12 | 2020-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1364 | y | absent | - | 2.3 |
| auto_pasc_D014815 | dwpc_transfer_mesh | 24 | 2019-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 1284 | y | absent | - | 1.3 |
| auto_pasc_D011392 | popularity_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1549 | y | absent | - | 0.5 |
| auto_pasc_D011392 | popularity_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1597 | y | absent | - | 0.5 |
| auto_pasc_D011392 | popularity_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1615 | y | absent | - | 0.4 |
| auto_pasc_D011392 | popularity_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1328 | y | absent | - | 0.9 |
| auto_pasc_D011392 | popularity_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1319 | y | absent | - | 0.8 |
| auto_pasc_D011392 | popularity_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1250 | y | absent | - | 0.7 |
| auto_pasc_D011392 | abc_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1290 | y | absent | - | 2.2 |
| auto_pasc_D011392 | abc_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1279 | y | absent | - | 2.1 |
| auto_pasc_D011392 | abc_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1260 | y | absent | - | 2.3 |
| auto_pasc_D011392 | dwpc_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1395 | y | absent | - | 2.9 |
| auto_pasc_D011392 | dwpc_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1375 | y | absent | - | 2.5 |
| auto_pasc_D011392 | dwpc_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1373 | y | absent | - | 1.9 |
| auto_pasc_D012333 | popularity_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1562 | y | absent | - | 0.5 |
| auto_pasc_D012333 | popularity_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1615 | y | absent | - | 0.5 |
| auto_pasc_D012333 | popularity_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1597 | y | absent | - | 0.5 |
| auto_pasc_D012333 | popularity_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1318 | y | absent | - | 0.9 |
| auto_pasc_D012333 | popularity_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1250 | y | absent | - | 0.9 |
| auto_pasc_D012333 | popularity_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1204 | y | absent | - | 0.8 |
| auto_pasc_D012333 | abc_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1352 | y | absent | - | 3.1 |
| auto_pasc_D012333 | abc_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1241 | y | absent | - | 2.2 |
| auto_pasc_D012333 | abc_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1173 | y | absent | - | 1.8 |
| auto_pasc_D012333 | dwpc_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1436 | y | absent | - | 3.3 |
| auto_pasc_D012333 | dwpc_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1358 | y | absent | - | 2.2 |
| auto_pasc_D012333 | dwpc_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 1278 | y | absent | - | 1.1 |
| auto_pasc_D009570 | popularity_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1549 | y | absent | - | 0.5 |
| auto_pasc_D009570 | popularity_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1597 | y | absent | - | 0.6 |
| auto_pasc_D009570 | popularity_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1615 | y | absent | - | 0.5 |
| auto_pasc_D009570 | popularity_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1328 | y | absent | - | 0.9 |
| auto_pasc_D009570 | popularity_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1319 | y | absent | - | 0.8 |
| auto_pasc_D009570 | popularity_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1250 | y | absent | - | 0.8 |
| auto_pasc_D009570 | abc_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1290 | y | absent | - | 2.3 |
| auto_pasc_D009570 | abc_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1279 | y | absent | - | 2.0 |
| auto_pasc_D009570 | abc_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1260 | y | absent | - | 2.2 |
| auto_pasc_D009570 | dwpc_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1395 | y | absent | - | 2.9 |
| auto_pasc_D009570 | dwpc_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1375 | y | absent | - | 2.4 |
| auto_pasc_D009570 | dwpc_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 1373 | y | absent | - | 2.3 |
| auto_pasc_D000086462 | popularity_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1596 | y | absent | - | 0.5 |
| auto_pasc_D000086462 | popularity_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1554 | y | absent | - | 0.5 |
| auto_pasc_D000086462 | popularity_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1597 | y | absent | - | 0.7 |
| auto_pasc_D000086462 | popularity_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1325 | y | absent | - | 1.0 |
| auto_pasc_D000086462 | popularity_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1323 | y | absent | - | 0.9 |
| auto_pasc_D000086462 | popularity_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1215 | y | absent | - | 0.8 |
| auto_pasc_D000086462 | abc_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1310 | y | absent | - | 2.6 |
| auto_pasc_D000086462 | abc_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1365 | y | absent | - | 4.3 |
| auto_pasc_D000086462 | abc_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1202 | y | absent | - | 2.2 |
| auto_pasc_D000086462 | dwpc_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1409 | y | absent | - | 3.5 |
| auto_pasc_D000086462 | dwpc_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1457 | y | absent | - | 3.9 |
| auto_pasc_D000086462 | dwpc_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1311 | y | absent | - | 1.5 |
| auto_pasc_D004338 | popularity_mesh | 6 | 2020-09-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1573 | y | absent | - | 0.6 |
| auto_pasc_D004338 | popularity_mesh | 12 | 2020-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1616 | y | absent | - | 0.6 |
| auto_pasc_D004338 | popularity_mesh | 24 | 2019-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1597 | y | absent | - | 0.7 |
| auto_pasc_D004338 | popularity_transfer_mesh | 6 | 2020-09-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1302 | y | absent | - | 1.1 |
| auto_pasc_D004338 | popularity_transfer_mesh | 12 | 2020-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1225 | y | absent | - | 1.0 |
| auto_pasc_D004338 | popularity_transfer_mesh | 24 | 2019-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1201 | y | absent | - | 1.0 |
| auto_pasc_D004338 | abc_transfer_mesh | 6 | 2020-09-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1341 | y | absent | - | 3.7 |
| auto_pasc_D004338 | abc_transfer_mesh | 12 | 2020-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1201 | y | absent | - | 2.3 |
| auto_pasc_D004338 | abc_transfer_mesh | 24 | 2019-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1158 | y | absent | - | 2.1 |
| auto_pasc_D004338 | dwpc_transfer_mesh | 6 | 2020-09-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1421 | y | absent | - | 5.2 |
| auto_pasc_D004338 | dwpc_transfer_mesh | 12 | 2020-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1319 | y | absent | - | 3.5 |
| auto_pasc_D004338 | dwpc_transfer_mesh | 24 | 2019-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 1269 | y | absent | - | 1.5 |
| auto_pasc_D006854 | popularity_mesh | 6 | 2021-04-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1605 | y | ranked | 7 | 0.6 |
| auto_pasc_D006854 | popularity_mesh | 12 | 2020-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1569 | y | ranked | 9 | 0.5 |
| auto_pasc_D006854 | popularity_mesh | 24 | 2019-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1597 | y | ranked | 17 | 0.5 |
| auto_pasc_D006854 | popularity_transfer_mesh | 6 | 2021-04-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1319 | y | ranked | 1 | 1.0 |
| auto_pasc_D006854 | popularity_transfer_mesh | 12 | 2020-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1311 | y | ranked | 2 | 0.9 |
| auto_pasc_D006854 | popularity_transfer_mesh | 24 | 2019-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1214 | y | ranked | 3 | 0.8 |
| auto_pasc_D006854 | abc_transfer_mesh | 6 | 2021-04-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1292 | y | ranked | 1 | 2.1 |
| auto_pasc_D006854 | abc_transfer_mesh | 12 | 2020-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1349 | y | ranked | 2 | 3.1 |
| auto_pasc_D006854 | abc_transfer_mesh | 24 | 2019-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1188 | y | ranked | 3 | 1.6 |
| auto_pasc_D006854 | dwpc_transfer_mesh | 6 | 2021-04-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1368 | y | ranked | 1 | 2.7 |
| auto_pasc_D006854 | dwpc_transfer_mesh | 12 | 2020-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1438 | y | ranked | 77 | 4.2 |
| auto_pasc_D006854 | dwpc_transfer_mesh | 24 | 2019-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 1307 | y | ranked | 2 | 1.7 |
| auto_pasc_D007252 | popularity_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1588 | y | absent | - | 0.5 |
| auto_pasc_D007252 | popularity_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1646 | y | absent | - | 0.5 |
| auto_pasc_D007252 | popularity_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1616 | y | absent | - | 0.5 |
| auto_pasc_D007252 | popularity_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1327 | y | absent | - | 1.0 |
| auto_pasc_D007252 | popularity_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1327 | y | absent | - | 1.0 |
| auto_pasc_D007252 | popularity_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1217 | y | absent | - | 0.8 |
| auto_pasc_D007252 | abc_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1296 | y | absent | - | 2.3 |
| auto_pasc_D007252 | abc_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1294 | y | absent | - | 1.9 |
| auto_pasc_D007252 | abc_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1182 | y | absent | - | 1.9 |
| auto_pasc_D007252 | dwpc_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1401 | y | absent | - | 2.9 |
| auto_pasc_D007252 | dwpc_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1380 | y | absent | - | 2.8 |
| auto_pasc_D007252 | dwpc_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 1291 | y | absent | - | 1.6 |
| auto_pasc_D010455 | popularity_mesh | 6 | 2021-09-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1571 | y | absent | - | 0.6 |
| auto_pasc_D010455 | popularity_mesh | 12 | 2021-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1622 | y | absent | - | 0.5 |
| auto_pasc_D010455 | popularity_mesh | 24 | 2020-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1616 | y | absent | - | 0.5 |
| auto_pasc_D010455 | popularity_transfer_mesh | 6 | 2021-09-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1332 | y | absent | - | 1.2 |
| auto_pasc_D010455 | popularity_transfer_mesh | 12 | 2021-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1323 | y | absent | - | 0.9 |
| auto_pasc_D010455 | popularity_transfer_mesh | 24 | 2020-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1225 | y | absent | - | 0.8 |
| auto_pasc_D010455 | abc_transfer_mesh | 6 | 2021-09-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1296 | y | absent | - | 2.4 |
| auto_pasc_D010455 | abc_transfer_mesh | 12 | 2021-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1287 | y | absent | - | 2.1 |
| auto_pasc_D010455 | abc_transfer_mesh | 24 | 2020-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1201 | y | absent | - | 2.1 |
| auto_pasc_D010455 | dwpc_transfer_mesh | 6 | 2021-09-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1412 | y | absent | - | 3.0 |
| auto_pasc_D010455 | dwpc_transfer_mesh | 12 | 2021-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1379 | y | absent | - | 2.4 |
| auto_pasc_D010455 | dwpc_transfer_mesh | 24 | 2020-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 1319 | y | absent | - | 1.5 |
| auto_pasc_D009569 | popularity_mesh | 6 | 2021-02-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1633 | y | ranked | 15 | 0.5 |
| auto_pasc_D009569 | popularity_mesh | 12 | 2020-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1576 | y | ranked | 21 | 0.4 |
| auto_pasc_D009569 | popularity_mesh | 24 | 2019-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1597 | y | ranked | 30 | 0.4 |
| auto_pasc_D009569 | popularity_transfer_mesh | 6 | 2021-02-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1326 | y | ranked | 11 | 0.8 |
| auto_pasc_D009569 | popularity_transfer_mesh | 12 | 2020-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1285 | y | ranked | 17 | 0.8 |
| auto_pasc_D009569 | popularity_transfer_mesh | 24 | 2019-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1208 | y | ranked | 21 | 0.7 |
| auto_pasc_D009569 | abc_transfer_mesh | 6 | 2021-02-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1295 | y | ranked | 10 | 1.6 |
| auto_pasc_D009569 | abc_transfer_mesh | 12 | 2020-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1339 | y | ranked | 9 | 2.2 |
| auto_pasc_D009569 | abc_transfer_mesh | 24 | 2019-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1178 | y | ranked | 19 | 1.2 |
| auto_pasc_D009569 | dwpc_transfer_mesh | 6 | 2021-02-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1387 | y | ranked | 5 | 1.9 |
| auto_pasc_D009569 | dwpc_transfer_mesh | 12 | 2020-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1423 | y | ranked | 59 | 2.6 |
| auto_pasc_D009569 | dwpc_transfer_mesh | 24 | 2019-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 1297 | y | ranked | 15 | 1.1 |
| auto_pasc_D010750 | popularity_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1596 | y | absent | - | 0.4 |
| auto_pasc_D010750 | popularity_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1554 | y | absent | - | 0.4 |
| auto_pasc_D010750 | popularity_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1597 | y | absent | - | 0.4 |
| auto_pasc_D010750 | popularity_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1325 | y | absent | - | 0.8 |
| auto_pasc_D010750 | popularity_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1323 | y | absent | - | 0.7 |
| auto_pasc_D010750 | popularity_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1215 | y | absent | - | 0.6 |
| auto_pasc_D010750 | abc_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1310 | y | absent | - | 1.8 |
| auto_pasc_D010750 | abc_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1365 | y | absent | - | 2.7 |
| auto_pasc_D010750 | abc_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1202 | y | absent | - | 1.2 |
| auto_pasc_D010750 | dwpc_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1409 | y | absent | - | 2.1 |
| auto_pasc_D010750 | dwpc_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1457 | y | absent | - | 3.0 |
| auto_pasc_D010750 | dwpc_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 1311 | y | absent | - | 1.0 |
| auto_pasc_D053583 | popularity_mesh | 6 | 2021-04-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1605 | y | absent | - | 0.4 |
| auto_pasc_D053583 | popularity_mesh | 12 | 2020-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1569 | y | absent | - | 0.4 |
| auto_pasc_D053583 | popularity_mesh | 24 | 2019-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1597 | y | absent | - | 0.4 |
| auto_pasc_D053583 | popularity_transfer_mesh | 6 | 2021-04-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1319 | y | absent | - | 0.8 |
| auto_pasc_D053583 | popularity_transfer_mesh | 12 | 2020-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1311 | y | absent | - | 0.7 |
| auto_pasc_D053583 | popularity_transfer_mesh | 24 | 2019-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1214 | y | absent | - | 0.7 |
| auto_pasc_D053583 | abc_transfer_mesh | 6 | 2021-04-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1280 | y | absent | - | 1.6 |
| auto_pasc_D053583 | abc_transfer_mesh | 12 | 2020-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1342 | y | absent | - | 2.3 |
| auto_pasc_D053583 | abc_transfer_mesh | 24 | 2019-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1187 | y | absent | - | 1.2 |
| auto_pasc_D053583 | dwpc_transfer_mesh | 6 | 2021-04-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1367 | y | absent | - | 2.0 |
| auto_pasc_D053583 | dwpc_transfer_mesh | 12 | 2020-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1424 | y | absent | - | 2.5 |
| auto_pasc_D053583 | dwpc_transfer_mesh | 24 | 2019-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 1306 | y | absent | - | 1.0 |
| auto_pasc_D000071199 | popularity_mesh | 6 | 2021-01-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1646 | y | absent | - | 0.4 |
| auto_pasc_D000071199 | popularity_mesh | 12 | 2020-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1593 | y | absent | - | 0.4 |
| auto_pasc_D000071199 | popularity_mesh | 24 | 2019-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1597 | y | absent | - | 0.4 |
| auto_pasc_D000071199 | popularity_transfer_mesh | 6 | 2021-01-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1327 | y | absent | - | 0.7 |
| auto_pasc_D000071199 | popularity_transfer_mesh | 12 | 2020-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1279 | y | absent | - | 0.7 |
| auto_pasc_D000071199 | popularity_transfer_mesh | 24 | 2019-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1208 | y | absent | - | 0.6 |
| auto_pasc_D000071199 | abc_transfer_mesh | 6 | 2021-01-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1312 | y | absent | - | 1.5 |
| auto_pasc_D000071199 | abc_transfer_mesh | 12 | 2020-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1306 | y | absent | - | 2.0 |
| auto_pasc_D000071199 | abc_transfer_mesh | 24 | 2019-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1174 | y | absent | - | 1.2 |
| auto_pasc_D000071199 | dwpc_transfer_mesh | 6 | 2021-01-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1397 | y | absent | - | 1.8 |
| auto_pasc_D000071199 | dwpc_transfer_mesh | 12 | 2020-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1405 | y | absent | - | 2.3 |
| auto_pasc_D000071199 | dwpc_transfer_mesh | 24 | 2019-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 1293 | y | absent | - | 1.2 |
| auto_pasc_D000956 | popularity_mesh | 6 | 2021-06-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1596 | y | absent | - | 0.4 |
| auto_pasc_D000956 | popularity_mesh | 12 | 2020-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1554 | y | absent | - | 0.4 |
| auto_pasc_D000956 | popularity_mesh | 24 | 2019-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1597 | y | absent | - | 0.4 |
| auto_pasc_D000956 | popularity_transfer_mesh | 6 | 2021-06-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1325 | y | absent | - | 0.8 |
| auto_pasc_D000956 | popularity_transfer_mesh | 12 | 2020-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1323 | y | absent | - | 0.7 |
| auto_pasc_D000956 | popularity_transfer_mesh | 24 | 2019-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1215 | y | absent | - | 0.7 |
| auto_pasc_D000956 | abc_transfer_mesh | 6 | 2021-06-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1293 | y | absent | - | 1.7 |
| auto_pasc_D000956 | abc_transfer_mesh | 12 | 2020-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1359 | y | absent | - | 2.6 |
| auto_pasc_D000956 | abc_transfer_mesh | 24 | 2019-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1196 | y | absent | - | 1.2 |
| auto_pasc_D000956 | dwpc_transfer_mesh | 6 | 2021-06-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1386 | y | absent | - | 2.0 |
| auto_pasc_D000956 | dwpc_transfer_mesh | 12 | 2020-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1447 | y | absent | - | 3.0 |
| auto_pasc_D000956 | dwpc_transfer_mesh | 24 | 2019-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 1309 | y | absent | - | 1.1 |
| auto_pasc_D000086782 | popularity_mesh | 6 | 2022-09-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1504 | y | absent | - | 0.4 |
| auto_pasc_D000086782 | popularity_mesh | 12 | 2022-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1561 | y | absent | - | 0.4 |
| auto_pasc_D000086782 | popularity_mesh | 24 | 2021-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1622 | y | absent | - | 0.4 |
| auto_pasc_D000086782 | popularity_transfer_mesh | 6 | 2022-09-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1288 | y | absent | - | 0.9 |
| auto_pasc_D000086782 | popularity_transfer_mesh | 12 | 2022-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1315 | y | absent | - | 0.8 |
| auto_pasc_D000086782 | popularity_transfer_mesh | 24 | 2021-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1323 | y | absent | - | 0.7 |
| auto_pasc_D000086782 | abc_transfer_mesh | 6 | 2022-09-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1198 | y | absent | - | 2.1 |
| auto_pasc_D000086782 | abc_transfer_mesh | 12 | 2022-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1236 | y | absent | - | 1.9 |
| auto_pasc_D000086782 | abc_transfer_mesh | 24 | 2021-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1287 | y | absent | - | 1.5 |
| auto_pasc_D000086782 | dwpc_transfer_mesh | 6 | 2022-09-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1307 | y | absent | - | 2.5 |
| auto_pasc_D000086782 | dwpc_transfer_mesh | 12 | 2022-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1339 | y | absent | - | 2.0 |
| auto_pasc_D000086782 | dwpc_transfer_mesh | 24 | 2021-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 1379 | y | absent | - | 1.2 |
| auto_pasc_D000935 | popularity_mesh | 6 | 2020-10-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1569 | y | absent | - | 0.4 |
| auto_pasc_D000935 | popularity_mesh | 12 | 2020-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1615 | y | absent | - | 0.4 |
| auto_pasc_D000935 | popularity_mesh | 24 | 2019-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1597 | y | absent | - | 0.4 |
| auto_pasc_D000935 | popularity_transfer_mesh | 6 | 2020-10-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1311 | y | absent | - | 0.7 |
| auto_pasc_D000935 | popularity_transfer_mesh | 12 | 2020-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1227 | y | absent | - | 0.6 |
| auto_pasc_D000935 | popularity_transfer_mesh | 24 | 2019-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1201 | y | absent | - | 0.6 |
| auto_pasc_D000935 | abc_transfer_mesh | 6 | 2020-10-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1342 | y | absent | - | 2.3 |
| auto_pasc_D000935 | abc_transfer_mesh | 12 | 2020-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1211 | y | absent | - | 1.6 |
| auto_pasc_D000935 | abc_transfer_mesh | 24 | 2019-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1159 | y | absent | - | 1.2 |
| auto_pasc_D000935 | dwpc_transfer_mesh | 6 | 2020-10-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1424 | y | absent | - | 2.7 |
| auto_pasc_D000935 | dwpc_transfer_mesh | 12 | 2020-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1340 | y | absent | - | 1.4 |
| auto_pasc_D000935 | dwpc_transfer_mesh | 24 | 2019-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 1271 | y | absent | - | 0.9 |
| auto_pasc_D000928 | popularity_mesh | 6 | 2021-04-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1605 | y | absent | - | 0.4 |
| auto_pasc_D000928 | popularity_mesh | 12 | 2020-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1569 | y | absent | - | 0.4 |
| auto_pasc_D000928 | popularity_mesh | 24 | 2019-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1597 | y | absent | - | 0.4 |
| auto_pasc_D000928 | popularity_transfer_mesh | 6 | 2021-04-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1319 | y | absent | - | 0.7 |
| auto_pasc_D000928 | popularity_transfer_mesh | 12 | 2020-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1311 | y | absent | - | 0.7 |
| auto_pasc_D000928 | popularity_transfer_mesh | 24 | 2019-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1214 | y | absent | - | 0.6 |
| auto_pasc_D000928 | abc_transfer_mesh | 6 | 2021-04-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1292 | y | absent | - | 1.6 |
| auto_pasc_D000928 | abc_transfer_mesh | 12 | 2020-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1349 | y | absent | - | 2.4 |
| auto_pasc_D000928 | abc_transfer_mesh | 24 | 2019-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1188 | y | absent | - | 1.2 |
| auto_pasc_D000928 | dwpc_transfer_mesh | 6 | 2021-04-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1368 | y | absent | - | 2.0 |
| auto_pasc_D000928 | dwpc_transfer_mesh | 12 | 2020-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1438 | y | absent | - | 2.7 |
| auto_pasc_D000928 | dwpc_transfer_mesh | 24 | 2019-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 1307 | y | absent | - | 1.3 |
| auto_pasc_D005947 | popularity_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1562 | y | ranked | 37 | 0.5 |
| auto_pasc_D005947 | popularity_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1615 | y | ranked | 56 | 0.4 |
| auto_pasc_D005947 | popularity_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1597 | y | ranked | 58 | 0.4 |
| auto_pasc_D005947 | popularity_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1318 | y | ranked | 51 | 0.7 |
| auto_pasc_D005947 | popularity_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1250 | y | ranked | 78 | 0.6 |
| auto_pasc_D005947 | popularity_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1204 | y | ranked | 70 | 0.6 |
| auto_pasc_D005947 | abc_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1352 | y | ranked | 33 | 2.5 |
| auto_pasc_D005947 | abc_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1241 | y | ranked | 34 | 1.6 |
| auto_pasc_D005947 | abc_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1173 | y | ranked | 32 | 1.2 |
| auto_pasc_D005947 | dwpc_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1436 | y | ranked | 158 | 3.0 |
| auto_pasc_D005947 | dwpc_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1358 | y | ranked | 54 | 1.9 |
| auto_pasc_D005947 | dwpc_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 1278 | y | ranked | 31 | 1.2 |
| auto_pasc_D006442 | popularity_mesh | 6 | 2022-02-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1568 | y | absent | - | 0.4 |
| auto_pasc_D006442 | popularity_mesh | 12 | 2021-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1580 | y | absent | - | 0.4 |
| auto_pasc_D006442 | popularity_mesh | 24 | 2020-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1576 | y | absent | - | 0.6 |
| auto_pasc_D006442 | popularity_transfer_mesh | 6 | 2022-02-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1315 | y | absent | - | 0.9 |
| auto_pasc_D006442 | popularity_transfer_mesh | 12 | 2021-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1328 | y | absent | - | 0.8 |
| auto_pasc_D006442 | popularity_transfer_mesh | 24 | 2020-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1285 | y | absent | - | 0.7 |
| auto_pasc_D006442 | abc_transfer_mesh | 6 | 2022-02-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1242 | y | absent | - | 2.0 |
| auto_pasc_D006442 | abc_transfer_mesh | 12 | 2021-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1296 | y | absent | - | 1.9 |
| auto_pasc_D006442 | abc_transfer_mesh | 24 | 2020-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1314 | y | absent | - | 2.3 |
| auto_pasc_D006442 | dwpc_transfer_mesh | 6 | 2022-02-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1338 | y | absent | - | 2.5 |
| auto_pasc_D006442 | dwpc_transfer_mesh | 12 | 2021-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1403 | y | absent | - | 2.5 |
| auto_pasc_D006442 | dwpc_transfer_mesh | 24 | 2020-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 1406 | y | absent | - | 2.1 |
| auto_pasc_D008070 | popularity_mesh | 6 | 2021-12-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1538 | y | absent | - | 0.4 |
| auto_pasc_D008070 | popularity_mesh | 12 | 2021-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1596 | y | absent | - | 0.4 |
| auto_pasc_D008070 | popularity_mesh | 24 | 2020-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1603 | y | absent | - | 0.4 |
| auto_pasc_D008070 | popularity_transfer_mesh | 6 | 2021-12-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1319 | y | absent | - | 0.9 |
| auto_pasc_D008070 | popularity_transfer_mesh | 12 | 2021-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1325 | y | absent | - | 0.8 |
| auto_pasc_D008070 | popularity_transfer_mesh | 24 | 2020-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1265 | y | absent | - | 0.7 |
| auto_pasc_D008070 | abc_transfer_mesh | 6 | 2021-12-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1274 | y | absent | - | 2.4 |
| auto_pasc_D008070 | abc_transfer_mesh | 12 | 2021-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1310 | y | absent | - | 1.9 |
| auto_pasc_D008070 | abc_transfer_mesh | 24 | 2020-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1289 | y | absent | - | 2.2 |
| auto_pasc_D008070 | dwpc_transfer_mesh | 6 | 2021-12-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1386 | y | absent | - | 2.6 |
| auto_pasc_D008070 | dwpc_transfer_mesh | 12 | 2021-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1409 | y | absent | - | 1.9 |
| auto_pasc_D008070 | dwpc_transfer_mesh | 24 | 2020-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 1384 | y | absent | - | 1.3 |
| auto_pasc_D001798 | popularity_mesh | 6 | 2021-07-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1588 | y | absent | - | 0.5 |
| auto_pasc_D001798 | popularity_mesh | 12 | 2021-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1646 | y | absent | - | 0.4 |
| auto_pasc_D001798 | popularity_mesh | 24 | 2020-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1616 | y | absent | - | 0.4 |
| auto_pasc_D001798 | popularity_transfer_mesh | 6 | 2021-07-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1327 | y | absent | - | 0.9 |
| auto_pasc_D001798 | popularity_transfer_mesh | 12 | 2021-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1327 | y | absent | - | 0.8 |
| auto_pasc_D001798 | popularity_transfer_mesh | 24 | 2020-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1217 | y | absent | - | 0.7 |
| auto_pasc_D001798 | abc_transfer_mesh | 6 | 2021-07-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1305 | y | absent | - | 2.0 |
| auto_pasc_D001798 | abc_transfer_mesh | 12 | 2021-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1315 | y | absent | - | 2.3 |
| auto_pasc_D001798 | abc_transfer_mesh | 24 | 2020-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1188 | y | absent | - | 1.6 |
| auto_pasc_D001798 | dwpc_transfer_mesh | 6 | 2021-07-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1412 | y | absent | - | 2.6 |
| auto_pasc_D001798 | dwpc_transfer_mesh | 12 | 2021-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1400 | y | absent | - | 1.8 |
| auto_pasc_D001798 | dwpc_transfer_mesh | 24 | 2020-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 1301 | y | absent | - | 1.3 |
| auto_pasc_D005340 | popularity_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1588 | y | absent | - | 0.5 |
| auto_pasc_D005340 | popularity_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1646 | y | absent | - | 0.5 |
| auto_pasc_D005340 | popularity_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1616 | y | absent | - | 0.4 |
| auto_pasc_D005340 | popularity_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1327 | y | absent | - | 0.9 |
| auto_pasc_D005340 | popularity_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1327 | y | absent | - | 0.9 |
| auto_pasc_D005340 | popularity_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1217 | y | absent | - | 0.8 |
| auto_pasc_D005340 | abc_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1296 | y | absent | - | 2.0 |
| auto_pasc_D005340 | abc_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1294 | y | absent | - | 1.6 |
| auto_pasc_D005340 | abc_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1182 | y | absent | - | 1.3 |
| auto_pasc_D005340 | dwpc_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1401 | y | absent | - | 2.4 |
| auto_pasc_D005340 | dwpc_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1380 | y | absent | - | 2.1 |
| auto_pasc_D005340 | dwpc_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 1291 | y | absent | - | 1.2 |
| auto_pasc_D000090983 | popularity_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1605 | y | absent | - | 0.5 |
| auto_pasc_D000090983 | popularity_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1569 | y | absent | - | 0.4 |
| auto_pasc_D000090983 | popularity_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1597 | y | absent | - | 0.5 |
| auto_pasc_D000090983 | popularity_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1319 | y | absent | - | 0.8 |
| auto_pasc_D000090983 | popularity_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1311 | y | absent | - | 0.8 |
| auto_pasc_D000090983 | popularity_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1214 | y | absent | - | 0.7 |
| auto_pasc_D000090983 | abc_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1295 | y | absent | - | 1.9 |
| auto_pasc_D000090983 | abc_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1356 | y | absent | - | 2.9 |
| auto_pasc_D000090983 | abc_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1190 | y | absent | - | 1.4 |
| auto_pasc_D000090983 | dwpc_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1373 | y | absent | - | 2.4 |
| auto_pasc_D000090983 | dwpc_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1440 | y | absent | - | 3.4 |
| auto_pasc_D000090983 | dwpc_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 1309 | y | absent | - | 1.4 |
| auto_pasc_D000090985 | popularity_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1605 | y | absent | - | 0.5 |
| auto_pasc_D000090985 | popularity_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1569 | y | absent | - | 0.5 |
| auto_pasc_D000090985 | popularity_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1597 | y | absent | - | 0.5 |
| auto_pasc_D000090985 | popularity_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1319 | y | absent | - | 1.0 |
| auto_pasc_D000090985 | popularity_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1311 | y | absent | - | 0.8 |
| auto_pasc_D000090985 | popularity_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1214 | y | absent | - | 0.7 |
| auto_pasc_D000090985 | abc_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1295 | y | absent | - | 1.4 |
| auto_pasc_D000090985 | abc_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1356 | y | absent | - | 0.9 |
| auto_pasc_D000090985 | abc_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1190 | y | absent | - | 0.8 |
| auto_pasc_D000090985 | dwpc_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1373 | y | absent | - | 1.2 |
| auto_pasc_D000090985 | dwpc_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1440 | y | absent | - | 1.0 |
| auto_pasc_D000090985 | dwpc_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 1309 | y | absent | - | 1.0 |
| auto_pasc_D003562 | popularity_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1534 | y | absent | - | 0.5 |
| auto_pasc_D003562 | popularity_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1538 | y | absent | - | 0.5 |
| auto_pasc_D003562 | popularity_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1554 | y | absent | - | 0.4 |
| auto_pasc_D003562 | popularity_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1299 | y | absent | - | 1.0 |
| auto_pasc_D003562 | popularity_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1319 | y | absent | - | 0.9 |
| auto_pasc_D003562 | popularity_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1323 | y | absent | - | 0.8 |
| auto_pasc_D003562 | abc_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1209 | y | absent | - | 2.4 |
| auto_pasc_D003562 | abc_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1274 | y | absent | - | 2.4 |
| auto_pasc_D003562 | abc_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1365 | y | absent | - | 3.2 |
| auto_pasc_D003562 | dwpc_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1328 | y | absent | - | 3.1 |
| auto_pasc_D003562 | dwpc_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1386 | y | absent | - | 3.3 |
| auto_pasc_D003562 | dwpc_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1457 | y | absent | - | 1.5 |
| auto_pasc_D006898 | popularity_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1534 | y | absent | - | 0.5 |
| auto_pasc_D006898 | popularity_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1538 | y | absent | - | 0.5 |
| auto_pasc_D006898 | popularity_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1554 | y | absent | - | 0.5 |
| auto_pasc_D006898 | popularity_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1299 | y | absent | - | 1.0 |
| auto_pasc_D006898 | popularity_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1319 | y | absent | - | 0.9 |
| auto_pasc_D006898 | popularity_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1323 | y | absent | - | 1.1 |
| auto_pasc_D006898 | abc_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1209 | y | absent | - | 1.2 |
| auto_pasc_D006898 | abc_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1274 | y | absent | - | 1.2 |
| auto_pasc_D006898 | abc_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1365 | y | absent | - | 0.9 |
| auto_pasc_D006898 | dwpc_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1328 | y | absent | - | 1.4 |
| auto_pasc_D006898 | dwpc_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1386 | y | absent | - | 1.2 |
| auto_pasc_D006898 | dwpc_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 1457 | y | absent | - | 1.0 |
| auto_pasc_D008055 | popularity_mesh | 6 | 2022-03-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1561 | y | absent | - | 0.6 |
| auto_pasc_D008055 | popularity_mesh | 12 | 2021-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1571 | y | absent | - | 0.6 |
| auto_pasc_D008055 | popularity_mesh | 24 | 2020-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1573 | y | absent | - | 0.5 |
| auto_pasc_D008055 | popularity_transfer_mesh | 6 | 2022-03-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1315 | y | absent | - | 1.2 |
| auto_pasc_D008055 | popularity_transfer_mesh | 12 | 2021-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1332 | y | absent | - | 1.2 |
| auto_pasc_D008055 | popularity_transfer_mesh | 24 | 2020-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1302 | y | absent | - | 1.0 |
| auto_pasc_D008055 | abc_transfer_mesh | 6 | 2022-03-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1236 | y | absent | - | 2.6 |
| auto_pasc_D008055 | abc_transfer_mesh | 12 | 2021-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1296 | y | absent | - | 2.7 |
| auto_pasc_D008055 | abc_transfer_mesh | 24 | 2020-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1343 | y | absent | - | 3.5 |
| auto_pasc_D008055 | dwpc_transfer_mesh | 6 | 2022-03-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1339 | y | absent | - | 3.9 |
| auto_pasc_D008055 | dwpc_transfer_mesh | 12 | 2021-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1412 | y | absent | - | 2.1 |
| auto_pasc_D008055 | dwpc_transfer_mesh | 24 | 2020-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 1423 | y | absent | - | 1.8 |
| auto_pasc_D000577 | popularity_mesh | 6 | 2021-02-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1633 | y | absent | - | 0.8 |
| auto_pasc_D000577 | popularity_mesh | 12 | 2020-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1576 | y | absent | - | 0.5 |
| auto_pasc_D000577 | popularity_mesh | 24 | 2019-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1597 | y | absent | - | 0.5 |
| auto_pasc_D000577 | popularity_transfer_mesh | 6 | 2021-02-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1326 | y | absent | - | 1.0 |
| auto_pasc_D000577 | popularity_transfer_mesh | 12 | 2020-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1285 | y | absent | - | 0.9 |
| auto_pasc_D000577 | popularity_transfer_mesh | 24 | 2019-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1208 | y | absent | - | 0.8 |
| auto_pasc_D000577 | abc_transfer_mesh | 6 | 2021-02-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1298 | y | absent | - | 2.2 |
| auto_pasc_D000577 | abc_transfer_mesh | 12 | 2020-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1314 | y | absent | - | 3.5 |
| auto_pasc_D000577 | abc_transfer_mesh | 24 | 2019-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1176 | y | absent | - | 2.0 |
| auto_pasc_D000577 | dwpc_transfer_mesh | 6 | 2021-02-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1385 | y | absent | - | 2.8 |
| auto_pasc_D000577 | dwpc_transfer_mesh | 12 | 2020-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1406 | y | absent | - | 3.6 |
| auto_pasc_D000577 | dwpc_transfer_mesh | 24 | 2019-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 1295 | y | absent | - | 1.9 |
| auto_pasc_D012313 | popularity_mesh | 6 | 2021-09-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1571 | y | absent | - | 0.7 |
| auto_pasc_D012313 | popularity_mesh | 12 | 2021-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1622 | y | absent | - | 0.6 |
| auto_pasc_D012313 | popularity_mesh | 24 | 2020-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1616 | y | absent | - | 0.6 |
| auto_pasc_D012313 | popularity_transfer_mesh | 6 | 2021-09-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1332 | y | absent | - | 1.3 |
| auto_pasc_D012313 | popularity_transfer_mesh | 12 | 2021-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1323 | y | absent | - | 1.2 |
| auto_pasc_D012313 | popularity_transfer_mesh | 24 | 2020-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1225 | y | absent | - | 1.0 |
| auto_pasc_D012313 | abc_transfer_mesh | 6 | 2021-09-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1297 | y | absent | - | 3.3 |
| auto_pasc_D012313 | abc_transfer_mesh | 12 | 2021-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1293 | y | absent | - | 2.8 |
| auto_pasc_D012313 | abc_transfer_mesh | 24 | 2020-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1213 | y | absent | - | 2.6 |
| auto_pasc_D012313 | dwpc_transfer_mesh | 6 | 2021-09-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1412 | y | absent | - | 4.1 |
| auto_pasc_D012313 | dwpc_transfer_mesh | 12 | 2021-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1382 | y | absent | - | 3.7 |
| auto_pasc_D012313 | dwpc_transfer_mesh | 24 | 2020-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 1329 | y | absent | - | 2.8 |
| auto_pasc_D016753 | popularity_mesh | 6 | 2021-07-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1588 | y | absent | - | 0.9 |
| auto_pasc_D016753 | popularity_mesh | 12 | 2021-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1646 | y | absent | - | 1.0 |
| auto_pasc_D016753 | popularity_mesh | 24 | 2020-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1616 | y | absent | - | 0.9 |
| auto_pasc_D016753 | popularity_transfer_mesh | 6 | 2021-07-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1327 | y | absent | - | 1.6 |
| auto_pasc_D016753 | popularity_transfer_mesh | 12 | 2021-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1327 | y | absent | - | 1.4 |
| auto_pasc_D016753 | popularity_transfer_mesh | 24 | 2020-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1217 | y | absent | - | 1.2 |
| auto_pasc_D016753 | abc_transfer_mesh | 6 | 2021-07-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1300 | y | absent | - | 3.5 |
| auto_pasc_D016753 | abc_transfer_mesh | 12 | 2021-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1314 | y | absent | - | 3.1 |
| auto_pasc_D016753 | abc_transfer_mesh | 24 | 2020-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1188 | y | absent | - | 2.3 |
| auto_pasc_D016753 | dwpc_transfer_mesh | 6 | 2021-07-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1404 | y | absent | - | 4.4 |
| auto_pasc_D016753 | dwpc_transfer_mesh | 12 | 2021-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1392 | y | absent | - | 3.5 |
| auto_pasc_D016753 | dwpc_transfer_mesh | 24 | 2020-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 1301 | y | absent | - | 2.2 |
| auto_pasc_D042461 | popularity_mesh | 6 | 2020-12-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1554 | y | absent | - | 0.8 |
| auto_pasc_D042461 | popularity_mesh | 12 | 2020-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1603 | y | absent | - | 0.8 |
| auto_pasc_D042461 | popularity_mesh | 24 | 2019-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1597 | y | absent | - | 0.7 |
| auto_pasc_D042461 | popularity_transfer_mesh | 6 | 2020-12-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1323 | y | absent | - | 1.4 |
| auto_pasc_D042461 | popularity_transfer_mesh | 12 | 2020-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1265 | y | absent | - | 1.2 |
| auto_pasc_D042461 | popularity_transfer_mesh | 24 | 2019-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1205 | y | absent | - | 1.1 |
| auto_pasc_D042461 | abc_transfer_mesh | 6 | 2020-12-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1366 | y | absent | - | 4.5 |
| auto_pasc_D042461 | abc_transfer_mesh | 12 | 2020-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1292 | y | absent | - | 3.2 |
| auto_pasc_D042461 | abc_transfer_mesh | 24 | 2019-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1178 | y | absent | - | 2.0 |
| auto_pasc_D042461 | dwpc_transfer_mesh | 6 | 2020-12-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1458 | y | absent | - | 4.6 |
| auto_pasc_D042461 | dwpc_transfer_mesh | 12 | 2020-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1394 | y | absent | - | 3.4 |
| auto_pasc_D042461 | dwpc_transfer_mesh | 24 | 2019-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 1288 | y | absent | - | 1.5 |
| auto_pasc_D002118 | popularity_mesh | 6 | 2022-02-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1568 | y | ranked | 7 | 0.7 |
| auto_pasc_D002118 | popularity_mesh | 12 | 2021-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1580 | y | ranked | 14 | 0.6 |
| auto_pasc_D002118 | popularity_mesh | 24 | 2020-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1576 | y | ranked | 29 | 0.7 |
| auto_pasc_D002118 | popularity_transfer_mesh | 6 | 2022-02-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1315 | y | ranked | 3 | 1.3 |
| auto_pasc_D002118 | popularity_transfer_mesh | 12 | 2021-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1328 | y | ranked | 8 | 1.3 |
| auto_pasc_D002118 | popularity_transfer_mesh | 24 | 2020-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1285 | y | ranked | 21 | 1.1 |
| auto_pasc_D002118 | abc_transfer_mesh | 6 | 2022-02-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1248 | y | ranked | 2 | 3.2 |
| auto_pasc_D002118 | abc_transfer_mesh | 12 | 2021-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1310 | y | ranked | 3 | 3.0 |
| auto_pasc_D002118 | abc_transfer_mesh | 24 | 2020-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1340 | y | ranked | 14 | 3.3 |
| auto_pasc_D002118 | dwpc_transfer_mesh | 6 | 2022-02-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1345 | y | ranked | 2 | 3.4 |
| auto_pasc_D002118 | dwpc_transfer_mesh | 12 | 2021-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1419 | y | ranked | 3 | 3.3 |
| auto_pasc_D002118 | dwpc_transfer_mesh | 24 | 2020-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 1424 | y | ranked | 68 | 1.6 |
| auto_pasc_D003165 | popularity_mesh | 6 | 2022-11-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1481 | y | absent | - | 0.6 |
| auto_pasc_D003165 | popularity_mesh | 12 | 2022-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1543 | y | absent | - | 0.7 |
| auto_pasc_D003165 | popularity_mesh | 24 | 2021-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1597 | y | absent | - | 0.6 |
| auto_pasc_D003165 | popularity_transfer_mesh | 6 | 2022-11-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1281 | y | absent | - | 1.3 |
| auto_pasc_D003165 | popularity_transfer_mesh | 12 | 2022-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1305 | y | absent | - | 1.3 |
| auto_pasc_D003165 | popularity_transfer_mesh | 24 | 2021-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1319 | y | ranked | 17 | 1.1 |
| auto_pasc_D003165 | abc_transfer_mesh | 6 | 2022-11-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1184 | y | absent | - | 3.2 |
| auto_pasc_D003165 | abc_transfer_mesh | 12 | 2022-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1234 | y | absent | - | 2.9 |
| auto_pasc_D003165 | abc_transfer_mesh | 24 | 2021-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1281 | y | ranked | 13 | 2.3 |
| auto_pasc_D003165 | dwpc_transfer_mesh | 6 | 2022-11-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1295 | y | absent | - | 3.6 |
| auto_pasc_D003165 | dwpc_transfer_mesh | 12 | 2022-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1331 | y | absent | - | 2.3 |
| auto_pasc_D003165 | dwpc_transfer_mesh | 24 | 2021-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 1375 | y | ranked | 19 | 1.8 |
| auto_pasc_D011480 | popularity_mesh | 6 | 2022-10-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1492 | y | absent | - | 0.6 |
| auto_pasc_D011480 | popularity_mesh | 12 | 2022-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1555 | y | absent | - | 0.6 |
| auto_pasc_D011480 | popularity_mesh | 24 | 2021-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1605 | y | absent | - | 0.6 |
| auto_pasc_D011480 | popularity_transfer_mesh | 6 | 2022-10-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1285 | y | absent | - | 1.2 |
| auto_pasc_D011480 | popularity_transfer_mesh | 12 | 2022-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1314 | y | absent | - | 1.1 |
| auto_pasc_D011480 | popularity_transfer_mesh | 24 | 2021-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1319 | y | absent | - | 1.0 |
| auto_pasc_D011480 | abc_transfer_mesh | 6 | 2022-10-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1185 | y | absent | - | 3.0 |
| auto_pasc_D011480 | abc_transfer_mesh | 12 | 2022-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1236 | y | absent | - | 2.7 |
| auto_pasc_D011480 | abc_transfer_mesh | 24 | 2021-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1295 | y | absent | - | 2.3 |
| auto_pasc_D011480 | dwpc_transfer_mesh | 6 | 2022-10-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1302 | y | absent | - | 4.4 |
| auto_pasc_D011480 | dwpc_transfer_mesh | 12 | 2022-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1337 | y | absent | - | 2.0 |
| auto_pasc_D011480 | dwpc_transfer_mesh | 24 | 2021-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 1373 | y | absent | - | 1.8 |
| auto_pasc_D015164 | popularity_mesh | 6 | 2022-06-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1534 | y | absent | - | 0.6 |
| auto_pasc_D015164 | popularity_mesh | 12 | 2021-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1538 | y | absent | - | 0.6 |
| auto_pasc_D015164 | popularity_mesh | 24 | 2020-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1554 | y | absent | - | 0.5 |
| auto_pasc_D015164 | popularity_transfer_mesh | 6 | 2022-06-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1299 | y | absent | - | 1.2 |
| auto_pasc_D015164 | popularity_transfer_mesh | 12 | 2021-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1319 | y | absent | - | 1.1 |
| auto_pasc_D015164 | popularity_transfer_mesh | 24 | 2020-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1323 | y | absent | - | 1.1 |
| auto_pasc_D015164 | abc_transfer_mesh | 6 | 2022-06-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1210 | y | absent | - | 2.8 |
| auto_pasc_D015164 | abc_transfer_mesh | 12 | 2021-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1272 | y | absent | - | 2.7 |
| auto_pasc_D015164 | abc_transfer_mesh | 24 | 2020-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1360 | y | absent | - | 4.0 |
| auto_pasc_D015164 | dwpc_transfer_mesh | 6 | 2022-06-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1325 | y | absent | - | 3.3 |
| auto_pasc_D015164 | dwpc_transfer_mesh | 12 | 2021-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1385 | y | absent | - | 2.0 |
| auto_pasc_D015164 | dwpc_transfer_mesh | 24 | 2020-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 1448 | y | absent | - | 1.6 |
| auto_pasc_D016328 | popularity_mesh | 6 | 2021-11-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1549 | y | absent | - | 0.6 |
| auto_pasc_D016328 | popularity_mesh | 12 | 2021-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1597 | y | absent | - | 0.5 |
| auto_pasc_D016328 | popularity_mesh | 24 | 2020-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1615 | y | absent | - | 0.6 |
| auto_pasc_D016328 | popularity_transfer_mesh | 6 | 2021-11-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1328 | y | absent | - | 1.2 |
| auto_pasc_D016328 | popularity_transfer_mesh | 12 | 2021-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1319 | y | absent | - | 1.0 |
| auto_pasc_D016328 | popularity_transfer_mesh | 24 | 2020-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1250 | y | absent | - | 0.9 |
| auto_pasc_D016328 | abc_transfer_mesh | 6 | 2021-11-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1290 | y | absent | - | 2.7 |
| auto_pasc_D016328 | abc_transfer_mesh | 12 | 2021-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1281 | y | absent | - | 2.4 |
| auto_pasc_D016328 | abc_transfer_mesh | 24 | 2020-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1250 | y | absent | - | 2.4 |
| auto_pasc_D016328 | dwpc_transfer_mesh | 6 | 2021-11-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1395 | y | absent | - | 3.6 |
| auto_pasc_D016328 | dwpc_transfer_mesh | 12 | 2021-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1375 | y | absent | - | 1.6 |
| auto_pasc_D016328 | dwpc_transfer_mesh | 24 | 2020-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 1374 | y | absent | - | 1.4 |
| auto_pasc_D016875 | popularity_mesh | 6 | 2021-07-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1588 | y | absent | - | 0.6 |
| auto_pasc_D016875 | popularity_mesh | 12 | 2021-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1646 | y | absent | - | 0.6 |
| auto_pasc_D016875 | popularity_mesh | 24 | 2020-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1616 | y | absent | - | 0.5 |
| auto_pasc_D016875 | popularity_transfer_mesh | 6 | 2021-07-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1327 | y | absent | - | 1.0 |
| auto_pasc_D016875 | popularity_transfer_mesh | 12 | 2021-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1327 | y | absent | - | 1.0 |
| auto_pasc_D016875 | popularity_transfer_mesh | 24 | 2020-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1217 | y | absent | - | 0.8 |
| auto_pasc_D016875 | abc_transfer_mesh | 6 | 2021-07-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1302 | y | absent | - | 2.4 |
| auto_pasc_D016875 | abc_transfer_mesh | 12 | 2021-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1311 | y | absent | - | 2.3 |
| auto_pasc_D016875 | abc_transfer_mesh | 24 | 2020-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1188 | y | absent | - | 1.9 |
| auto_pasc_D016875 | dwpc_transfer_mesh | 6 | 2021-07-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1410 | y | absent | - | 3.0 |
| auto_pasc_D016875 | dwpc_transfer_mesh | 12 | 2021-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1395 | y | absent | - | 3.0 |
| auto_pasc_D016875 | dwpc_transfer_mesh | 24 | 2020-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 1301 | y | absent | - | 1.6 |
