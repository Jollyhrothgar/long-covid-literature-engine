# Backtest 2026-09-08T19:32:02Z

methods: popularity_mesh, popularity_transfer_mesh, abc_transfer_mesh; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_mesh@0m | 40 | 0.0063 | 1 | 1 | 1 | 1000000000 |
| abc_transfer_mesh@6m | 40 | 0.0881 | 6 | 19 | 23 | 167 |
| abc_transfer_mesh@12m | 40 | 0.0368 | 5 | 16 | 25 | 83 |
| abc_transfer_mesh@24m | 40 | 0.0146 | 0 | 10 | 25 | 151 |
| popularity_mesh@0m | 40 | 0.0021 | 0 | 1 | 1 | 1000000000 |
| popularity_mesh@6m | 40 | 0.0644 | 5 | 14 | 18 | 358 |
| popularity_mesh@12m | 40 | 0.0394 | 4 | 13 | 21 | 190 |
| popularity_mesh@24m | 40 | 0.0152 | 1 | 9 | 23 | 156 |
| popularity_transfer_mesh@0m | 40 | 0.0063 | 1 | 1 | 1 | 1000000000 |
| popularity_transfer_mesh@6m | 40 | 0.0837 | 7 | 17 | 21 | 129 |
| popularity_transfer_mesh@12m | 40 | 0.0369 | 4 | 12 | 23 | 122 |
| popularity_transfer_mesh@24m | 40 | 0.0203 | 3 | 9 | 22 | 154 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| abc_transfer_mesh@0m | 40 | 0.0063 | 1 | 1 | 1 | 1000000000 |
| abc_transfer_mesh@6m | 40 | 0.0881 | 6 | 19 | 23 | 167 |
| abc_transfer_mesh@12m | 40 | 0.0368 | 5 | 16 | 25 | 83 |
| abc_transfer_mesh@24m | 40 | 0.0146 | 0 | 10 | 25 | 151 |
| popularity_mesh@0m | 40 | 0.0021 | 0 | 1 | 1 | 1000000000 |
| popularity_mesh@6m | 40 | 0.0644 | 5 | 14 | 18 | 358 |
| popularity_mesh@12m | 40 | 0.0394 | 4 | 13 | 21 | 190 |
| popularity_mesh@24m | 40 | 0.0152 | 1 | 9 | 23 | 156 |
| popularity_transfer_mesh@0m | 40 | 0.0063 | 1 | 1 | 1 | 1000000000 |
| popularity_transfer_mesh@6m | 40 | 0.0837 | 7 | 17 | 21 | 129 |
| popularity_transfer_mesh@12m | 40 | 0.0369 | 4 | 12 | 23 | 122 |
| popularity_transfer_mesh@24m | 40 | 0.0203 | 3 | 9 | 22 | 154 |

## Lead time (largest offset with rank <= 50)

| tag | popularity_mesh | popularity_transfer_mesh | abc_transfer_mesh |
|---|---|---|---|
| auto_pasc_D019438 | - | 6 | 6 |
| auto_pasc_D035683 | 6 | 6 | 6 |
| auto_pasc_D000911 | 24 | 24 | 24 |
| auto_pasc_D014815 | - | 6 | 6 |
| auto_pasc_D011392 | - | - | - |
| auto_pasc_D012333 | 24 | 24 | 24 |
| auto_pasc_D009570 | 12 | 6 | 6 |
| auto_pasc_D000086462 | 6 | 24 | 12 |
| auto_pasc_D004338 | - | 6 | 12 |
| auto_pasc_D006854 | 24 | 24 | 24 |
| auto_pasc_D007252 | 24 | 6 | 24 |
| auto_pasc_D010455 | 24 | 24 | 24 |
| auto_pasc_D009569 | 6 | 6 | 12 |
| auto_pasc_D010750 | 6 | 12 | 12 |
| auto_pasc_D053583 | 6 | - | 6 |
| auto_pasc_D000071199 | - | - | - |
| auto_pasc_D000956 | 24 | 24 | 24 |
| auto_pasc_D000086782 | 24 | 24 | - |
| auto_pasc_D000935 | - | - | - |
| auto_pasc_D000928 | 12 | 24 | 24 |
| auto_pasc_D005947 | - | - | - |
| auto_pasc_D006442 | - | - | - |
| auto_pasc_D008070 | 24 | 12 | 12 |
| auto_pasc_D001798 | - | - | 6 |
| auto_pasc_D005340 | - | - | - |
| auto_pasc_D000090983 | - | - | - |
| auto_pasc_D000090985 | - | - | - |
| auto_pasc_D003562 | - | - | - |
| auto_pasc_D006898 | - | - | - |
| auto_pasc_D008055 | 12 | - | 12 |
| auto_pasc_D000577 | - | 6 | 6 |
| auto_pasc_D012313 | - | - | - |
| auto_pasc_D016753 | 12 | 12 | 24 |
| auto_pasc_D042461 | - | - | - |
| auto_pasc_D002118 | 12 | 12 | 12 |
| auto_pasc_D003165 | - | - | 24 |
| auto_pasc_D011480 | 24 | 24 | 24 |
| auto_pasc_D015164 | - | - | - |
| auto_pasc_D016328 | 12 | 12 | 12 |
| auto_pasc_D016875 | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| auto_pasc_D019438 | popularity_mesh | 0 | 2021-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 6329 | y | absent | - | 0.5 |
| auto_pasc_D019438 | popularity_mesh | 6 | 2020-12-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 6228 | y | ranked | 1598 | 0.4 |
| auto_pasc_D019438 | popularity_mesh | 12 | 2020-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 6401 | y | ranked | 1739 | 0.4 |
| auto_pasc_D019438 | popularity_mesh | 24 | 2019-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 6318 | y | ranked | 1767 | 0.4 |
| auto_pasc_D019438 | popularity_transfer_mesh | 0 | 2021-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 5057 | y | absent | - | 0.9 |
| auto_pasc_D019438 | popularity_transfer_mesh | 6 | 2020-12-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 5038 | y | ranked | 11 | 0.7 |
| auto_pasc_D019438 | popularity_transfer_mesh | 12 | 2020-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 4778 | y | ranked | 73 | 0.7 |
| auto_pasc_D019438 | popularity_transfer_mesh | 24 | 2019-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 4557 | y | ranked | 966 | 0.6 |
| auto_pasc_D019438 | abc_transfer_mesh | 0 | 2021-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 6171 | y | absent | - | 6.0 |
| auto_pasc_D019438 | abc_transfer_mesh | 6 | 2020-12-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 6344 | y | ranked | 20 | 7.7 |
| auto_pasc_D019438 | abc_transfer_mesh | 12 | 2020-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 6299 | y | ranked | 167 | 5.7 |
| auto_pasc_D019438 | abc_transfer_mesh | 24 | 2019-06-06 | 2021-06-06 | 2021-06-06 | 2021-02-02 | 6151 | y | ranked | 1559 | 3.9 |
| auto_pasc_D035683 | popularity_mesh | 0 | 2021-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 6329 | y | absent | - | 0.4 |
| auto_pasc_D035683 | popularity_mesh | 6 | 2020-12-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 6228 | y | ranked | 35 | 0.4 |
| auto_pasc_D035683 | popularity_mesh | 12 | 2020-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 6401 | y | ranked | 70 | 0.4 |
| auto_pasc_D035683 | popularity_mesh | 24 | 2019-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 6318 | y | ranked | 100 | 0.4 |
| auto_pasc_D035683 | popularity_transfer_mesh | 0 | 2021-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 5057 | y | absent | - | 0.8 |
| auto_pasc_D035683 | popularity_transfer_mesh | 6 | 2020-12-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 5038 | y | ranked | 47 | 0.7 |
| auto_pasc_D035683 | popularity_transfer_mesh | 12 | 2020-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 4778 | y | ranked | 91 | 0.7 |
| auto_pasc_D035683 | popularity_transfer_mesh | 24 | 2019-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 4557 | y | ranked | 102 | 0.6 |
| auto_pasc_D035683 | abc_transfer_mesh | 0 | 2021-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 6183 | y | absent | - | 6.2 |
| auto_pasc_D035683 | abc_transfer_mesh | 6 | 2020-12-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 6359 | y | ranked | 34 | 8.0 |
| auto_pasc_D035683 | abc_transfer_mesh | 12 | 2020-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 6322 | y | ranked | 76 | 6.3 |
| auto_pasc_D035683 | abc_transfer_mesh | 24 | 2019-06-26 | 2021-06-26 | 2021-06-26 | 2021-04-06 | 6154 | y | ranked | 97 | 3.8 |
| auto_pasc_D000911 | popularity_mesh | 0 | 2021-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 6212 | y | absent | - | 0.4 |
| auto_pasc_D000911 | popularity_mesh | 6 | 2021-02-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 6506 | y | ranked | 1 | 0.4 |
| auto_pasc_D000911 | popularity_mesh | 12 | 2020-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 6319 | y | ranked | 2 | 0.4 |
| auto_pasc_D000911 | popularity_mesh | 24 | 2019-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 6318 | y | ranked | 10 | 0.5 |
| auto_pasc_D000911 | popularity_transfer_mesh | 0 | 2021-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 5018 | y | absent | - | 0.8 |
| auto_pasc_D000911 | popularity_transfer_mesh | 6 | 2021-02-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 5050 | y | ranked | 2 | 0.7 |
| auto_pasc_D000911 | popularity_transfer_mesh | 12 | 2020-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 4868 | y | ranked | 6 | 0.7 |
| auto_pasc_D000911 | popularity_transfer_mesh | 24 | 2019-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 4571 | y | ranked | 19 | 0.7 |
| auto_pasc_D000911 | abc_transfer_mesh | 0 | 2021-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 6096 | y | absent | - | 6.3 |
| auto_pasc_D000911 | abc_transfer_mesh | 6 | 2021-02-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 6279 | y | ranked | 1 | 5.9 |
| auto_pasc_D000911 | abc_transfer_mesh | 12 | 2020-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 6282 | y | ranked | 3 | 6.4 |
| auto_pasc_D000911 | abc_transfer_mesh | 24 | 2019-08-03 | 2021-08-03 | 2021-08-03 | 2021-03-17 | 6160 | y | ranked | 15 | 4.4 |
| auto_pasc_D014815 | popularity_mesh | 0 | 2021-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 6329 | y | absent | - | 0.4 |
| auto_pasc_D014815 | popularity_mesh | 6 | 2020-12-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 6228 | y | ranked | 107 | 0.4 |
| auto_pasc_D014815 | popularity_mesh | 12 | 2020-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 6401 | y | ranked | 161 | 0.4 |
| auto_pasc_D014815 | popularity_mesh | 24 | 2019-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 6318 | y | ranked | 175 | 0.4 |
| auto_pasc_D014815 | popularity_transfer_mesh | 0 | 2021-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 5057 | y | absent | - | 0.8 |
| auto_pasc_D014815 | popularity_transfer_mesh | 6 | 2020-12-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 5038 | y | ranked | 37 | 0.7 |
| auto_pasc_D014815 | popularity_transfer_mesh | 12 | 2020-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 4778 | y | ranked | 122 | 0.7 |
| auto_pasc_D014815 | popularity_transfer_mesh | 24 | 2019-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 4557 | y | ranked | 136 | 0.6 |
| auto_pasc_D014815 | abc_transfer_mesh | 0 | 2021-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 6165 | y | absent | - | 6.5 |
| auto_pasc_D014815 | abc_transfer_mesh | 6 | 2020-12-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 6335 | y | ranked | 30 | 8.2 |
| auto_pasc_D014815 | abc_transfer_mesh | 12 | 2020-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 6285 | y | ranked | 83 | 6.3 |
| auto_pasc_D014815 | abc_transfer_mesh | 24 | 2019-06-01 | 2021-06-01 | 2021-06-01 | 2021-02-22 | 6148 | y | ranked | 138 | 3.8 |
| auto_pasc_D011392 | popularity_mesh | 0 | 2022-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6105 | y | absent | - | 0.4 |
| auto_pasc_D011392 | popularity_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6077 | y | ranked | 363 | 0.4 |
| auto_pasc_D011392 | popularity_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6358 | y | ranked | 491 | 0.4 |
| auto_pasc_D011392 | popularity_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6435 | y | ranked | 866 | 0.4 |
| auto_pasc_D011392 | popularity_transfer_mesh | 0 | 2022-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 4955 | y | absent | - | 0.9 |
| auto_pasc_D011392 | popularity_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 4987 | y | ranked | 234 | 0.8 |
| auto_pasc_D011392 | popularity_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 5045 | y | ranked | 385 | 0.8 |
| auto_pasc_D011392 | popularity_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 4737 | y | ranked | 1064 | 0.6 |
| auto_pasc_D011392 | abc_transfer_mesh | 0 | 2022-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 5895 | y | absent | - | 7.1 |
| auto_pasc_D011392 | abc_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6045 | y | ranked | 183 | 6.7 |
| auto_pasc_D011392 | abc_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6205 | y | ranked | 311 | 6.1 |
| auto_pasc_D011392 | abc_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6310 | y | ranked | 766 | 5.4 |
| auto_pasc_D012333 | popularity_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 6358 | y | absent | - | 0.4 |
| auto_pasc_D012333 | popularity_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 6252 | y | ranked | 2 | 0.4 |
| auto_pasc_D012333 | popularity_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 6435 | y | ranked | 8 | 0.4 |
| auto_pasc_D012333 | popularity_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 6318 | y | ranked | 11 | 0.4 |
| auto_pasc_D012333 | popularity_transfer_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 5045 | y | absent | - | 0.8 |
| auto_pasc_D012333 | popularity_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 4998 | y | ranked | 6 | 0.7 |
| auto_pasc_D012333 | popularity_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 4737 | y | ranked | 16 | 0.7 |
| auto_pasc_D012333 | popularity_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 4545 | y | ranked | 18 | 0.6 |
| auto_pasc_D012333 | abc_transfer_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 6187 | y | absent | - | 6.3 |
| auto_pasc_D012333 | abc_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 6316 | y | ranked | 5 | 8.7 |
| auto_pasc_D012333 | abc_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 6276 | y | ranked | 17 | 4.8 |
| auto_pasc_D012333 | abc_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-04-15 | 6129 | y | ranked | 17 | 3.8 |
| auto_pasc_D009570 | popularity_mesh | 0 | 2022-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6105 | y | absent | - | 0.4 |
| auto_pasc_D009570 | popularity_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6077 | y | ranked | 26 | 0.4 |
| auto_pasc_D009570 | popularity_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6358 | y | ranked | 50 | 0.4 |
| auto_pasc_D009570 | popularity_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6435 | y | ranked | 139 | 0.4 |
| auto_pasc_D009570 | popularity_transfer_mesh | 0 | 2022-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 4955 | y | absent | - | 0.9 |
| auto_pasc_D009570 | popularity_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 4987 | y | ranked | 39 | 0.8 |
| auto_pasc_D009570 | popularity_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 5045 | y | ranked | 93 | 0.8 |
| auto_pasc_D009570 | popularity_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 4737 | y | ranked | 544 | 0.7 |
| auto_pasc_D009570 | abc_transfer_mesh | 0 | 2022-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 5895 | y | absent | - | 6.9 |
| auto_pasc_D009570 | abc_transfer_mesh | 6 | 2021-11-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6045 | y | ranked | 20 | 6.6 |
| auto_pasc_D009570 | abc_transfer_mesh | 12 | 2021-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6205 | y | ranked | 51 | 5.7 |
| auto_pasc_D009570 | abc_transfer_mesh | 24 | 2020-05-24 | 2022-05-24 | 2022-05-24 | 2021-12-09 | 6310 | y | ranked | 211 | 5.5 |
| auto_pasc_D000086462 | popularity_mesh | 0 | 2021-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6045 | y | absent | - | 0.4 |
| auto_pasc_D000086462 | popularity_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6329 | y | ranked | 21 | 0.4 |
| auto_pasc_D000086462 | popularity_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6228 | y | ranked | 94 | 0.4 |
| auto_pasc_D000086462 | popularity_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6318 | y | ranked | 156 | 0.4 |
| auto_pasc_D000086462 | popularity_transfer_mesh | 0 | 2021-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 4991 | y | absent | - | 0.9 |
| auto_pasc_D000086462 | popularity_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 5057 | y | ranked | 4 | 0.8 |
| auto_pasc_D000086462 | popularity_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 5038 | y | ranked | 13 | 0.7 |
| auto_pasc_D000086462 | popularity_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 4618 | y | ranked | 43 | 0.7 |
| auto_pasc_D000086462 | abc_transfer_mesh | 0 | 2021-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6031 | y | absent | - | 8.1 |
| auto_pasc_D000086462 | abc_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6179 | y | ranked | 14 | 6.1 |
| auto_pasc_D000086462 | abc_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6358 | y | ranked | 49 | 7.7 |
| auto_pasc_D000086462 | abc_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6212 | y | ranked | 228 | 3.9 |
| auto_pasc_D004338 | popularity_mesh | 0 | 2021-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 6452 | y | absent | - | 0.4 |
| auto_pasc_D004338 | popularity_mesh | 6 | 2020-09-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 6305 | y | ranked | 70 | 0.4 |
| auto_pasc_D004338 | popularity_mesh | 12 | 2020-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 6452 | y | ranked | 110 | 0.4 |
| auto_pasc_D004338 | popularity_mesh | 24 | 2019-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 6318 | y | ranked | 115 | 0.4 |
| auto_pasc_D004338 | popularity_transfer_mesh | 0 | 2021-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 5046 | y | absent | - | 0.8 |
| auto_pasc_D004338 | popularity_transfer_mesh | 6 | 2020-09-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 4927 | y | ranked | 23 | 0.8 |
| auto_pasc_D004338 | popularity_transfer_mesh | 12 | 2020-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 4662 | y | ranked | 102 | 0.7 |
| auto_pasc_D004338 | popularity_transfer_mesh | 24 | 2019-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 4524 | y | ranked | 125 | 0.6 |
| auto_pasc_D004338 | abc_transfer_mesh | 0 | 2021-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 6241 | y | absent | - | 5.8 |
| auto_pasc_D004338 | abc_transfer_mesh | 6 | 2020-09-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 6312 | y | ranked | 11 | 6.8 |
| auto_pasc_D004338 | abc_transfer_mesh | 12 | 2020-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 6237 | y | ranked | 49 | 4.5 |
| auto_pasc_D004338 | abc_transfer_mesh | 24 | 2019-03-02 | 2021-03-02 | 2021-03-02 | 2021-01-01 | 6108 | y | ranked | 60 | 4.0 |
| auto_pasc_D006854 | popularity_mesh | 0 | 2021-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 6117 | y | absent | - | 1.5 |
| auto_pasc_D006854 | popularity_mesh | 6 | 2021-04-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 6406 | y | ranked | 15 | 0.4 |
| auto_pasc_D006854 | popularity_mesh | 12 | 2020-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 6279 | y | ranked | 23 | 0.4 |
| auto_pasc_D006854 | popularity_mesh | 24 | 2019-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 6318 | y | ranked | 49 | 0.4 |
| auto_pasc_D006854 | popularity_transfer_mesh | 0 | 2021-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 4991 | y | absent | - | 0.8 |
| auto_pasc_D006854 | popularity_transfer_mesh | 6 | 2021-04-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 5051 | y | ranked | 4 | 0.8 |
| auto_pasc_D006854 | popularity_transfer_mesh | 12 | 2020-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 4967 | y | ranked | 6 | 0.7 |
| auto_pasc_D006854 | popularity_transfer_mesh | 24 | 2019-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 4596 | y | ranked | 14 | 0.6 |
| auto_pasc_D006854 | abc_transfer_mesh | 0 | 2021-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 6053 | y | absent | - | 7.6 |
| auto_pasc_D006854 | abc_transfer_mesh | 6 | 2021-04-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 6224 | y | ranked | 8 | 5.6 |
| auto_pasc_D006854 | abc_transfer_mesh | 12 | 2020-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 6330 | y | ranked | 11 | 7.4 |
| auto_pasc_D006854 | abc_transfer_mesh | 24 | 2019-10-11 | 2021-10-11 | 2021-10-11 | 2021-07-01 | 6191 | y | ranked | 20 | 3.9 |
| auto_pasc_D007252 | popularity_mesh | 0 | 2022-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 6253 | y | absent | - | 0.4 |
| auto_pasc_D007252 | popularity_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 6255 | y | ranked | 6 | 0.4 |
| auto_pasc_D007252 | popularity_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 6551 | y | ranked | 11 | 0.4 |
| auto_pasc_D007252 | popularity_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 6452 | y | ranked | 38 | 0.4 |
| auto_pasc_D007252 | popularity_transfer_mesh | 0 | 2022-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 4983 | y | absent | - | 0.8 |
| auto_pasc_D007252 | popularity_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 5028 | y | ranked | 20 | 0.8 |
| auto_pasc_D007252 | popularity_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 5043 | y | ranked | 69 | 0.7 |
| auto_pasc_D007252 | popularity_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 4624 | y | ranked | 263 | 0.7 |
| auto_pasc_D007252 | abc_transfer_mesh | 0 | 2022-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 5969 | y | absent | - | 6.8 |
| auto_pasc_D007252 | abc_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 6115 | y | ranked | 1 | 6.1 |
| auto_pasc_D007252 | abc_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 6292 | y | ranked | 6 | 5.6 |
| auto_pasc_D007252 | abc_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-08-03 | 6213 | y | ranked | 48 | 5.0 |
| auto_pasc_D010455 | popularity_mesh | 0 | 2022-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 6165 | y | absent | - | 0.5 |
| auto_pasc_D010455 | popularity_mesh | 6 | 2021-09-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 6178 | y | absent | - | 0.4 |
| auto_pasc_D010455 | popularity_mesh | 12 | 2021-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 6452 | y | ranked | 4 | 0.4 |
| auto_pasc_D010455 | popularity_mesh | 24 | 2020-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 6452 | y | ranked | 14 | 0.4 |
| auto_pasc_D010455 | popularity_transfer_mesh | 0 | 2022-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 4973 | y | absent | - | 0.9 |
| auto_pasc_D010455 | popularity_transfer_mesh | 6 | 2021-09-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 5020 | y | absent | - | 0.9 |
| auto_pasc_D010455 | popularity_transfer_mesh | 12 | 2021-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 5046 | y | ranked | 22 | 0.8 |
| auto_pasc_D010455 | popularity_transfer_mesh | 24 | 2020-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 4662 | y | ranked | 50 | 0.6 |
| auto_pasc_D010455 | abc_transfer_mesh | 0 | 2022-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 5925 | y | absent | - | 6.8 |
| auto_pasc_D010455 | abc_transfer_mesh | 6 | 2021-09-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 6086 | y | absent | - | 6.0 |
| auto_pasc_D010455 | abc_transfer_mesh | 12 | 2021-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 6244 | y | ranked | 6 | 5.5 |
| auto_pasc_D010455 | abc_transfer_mesh | 24 | 2020-03-07 | 2022-03-07 | 2022-03-07 | 2021-08-04 | 6240 | y | ranked | 15 | 4.4 |
| auto_pasc_D009569 | popularity_mesh | 0 | 2021-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 6212 | y | absent | - | 0.4 |
| auto_pasc_D009569 | popularity_mesh | 6 | 2021-02-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 6506 | y | ranked | 47 | 0.4 |
| auto_pasc_D009569 | popularity_mesh | 12 | 2020-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 6319 | y | ranked | 67 | 0.5 |
| auto_pasc_D009569 | popularity_mesh | 24 | 2019-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 6318 | y | ranked | 105 | 0.4 |
| auto_pasc_D009569 | popularity_transfer_mesh | 0 | 2021-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 5018 | y | absent | - | 0.9 |
| auto_pasc_D009569 | popularity_transfer_mesh | 6 | 2021-02-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 5050 | y | ranked | 35 | 0.7 |
| auto_pasc_D009569 | popularity_transfer_mesh | 12 | 2020-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 4868 | y | ranked | 60 | 0.7 |
| auto_pasc_D009569 | popularity_transfer_mesh | 24 | 2019-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 4571 | y | ranked | 79 | 0.6 |
| auto_pasc_D009569 | abc_transfer_mesh | 0 | 2021-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 6114 | y | absent | - | 6.0 |
| auto_pasc_D009569 | abc_transfer_mesh | 6 | 2021-02-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 6299 | y | ranked | 25 | 6.0 |
| auto_pasc_D009569 | abc_transfer_mesh | 12 | 2020-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 6319 | y | ranked | 42 | 8.3 |
| auto_pasc_D009569 | abc_transfer_mesh | 24 | 2019-08-26 | 2021-08-26 | 2021-08-26 | 2021-02-01 | 6167 | y | ranked | 69 | 3.9 |
| auto_pasc_D010750 | popularity_mesh | 0 | 2021-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6045 | y | absent | - | 0.4 |
| auto_pasc_D010750 | popularity_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6329 | y | ranked | 34 | 0.4 |
| auto_pasc_D010750 | popularity_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6228 | y | ranked | 190 | 0.4 |
| auto_pasc_D010750 | popularity_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6318 | y | ranked | 278 | 0.5 |
| auto_pasc_D010750 | popularity_transfer_mesh | 0 | 2021-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 4991 | y | absent | - | 1.0 |
| auto_pasc_D010750 | popularity_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 5057 | y | ranked | 11 | 0.8 |
| auto_pasc_D010750 | popularity_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 5038 | y | ranked | 38 | 0.8 |
| auto_pasc_D010750 | popularity_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 4618 | y | ranked | 410 | 0.6 |
| auto_pasc_D010750 | abc_transfer_mesh | 0 | 2021-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6031 | y | absent | - | 6.9 |
| auto_pasc_D010750 | abc_transfer_mesh | 6 | 2021-06-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6179 | y | ranked | 18 | 5.9 |
| auto_pasc_D010750 | abc_transfer_mesh | 12 | 2020-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6358 | y | ranked | 50 | 7.9 |
| auto_pasc_D010750 | abc_transfer_mesh | 24 | 2019-12-23 | 2021-12-23 | 2021-12-23 | 2021-09-17 | 6212 | y | ranked | 336 | 4.0 |
| auto_pasc_D053583 | popularity_mesh | 0 | 2021-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 6117 | y | absent | - | 0.4 |
| auto_pasc_D053583 | popularity_mesh | 6 | 2021-04-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 6406 | y | ranked | 44 | 0.4 |
| auto_pasc_D053583 | popularity_mesh | 12 | 2020-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 6279 | y | ranked | 74 | 0.4 |
| auto_pasc_D053583 | popularity_mesh | 24 | 2019-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 6318 | y | ranked | 124 | 0.4 |
| auto_pasc_D053583 | popularity_transfer_mesh | 0 | 2021-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 4991 | y | absent | - | 0.9 |
| auto_pasc_D053583 | popularity_transfer_mesh | 6 | 2021-04-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 5051 | y | ranked | 56 | 0.8 |
| auto_pasc_D053583 | popularity_transfer_mesh | 12 | 2020-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 4967 | y | ranked | 81 | 0.7 |
| auto_pasc_D053583 | popularity_transfer_mesh | 24 | 2019-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 4596 | y | ranked | 110 | 0.6 |
| auto_pasc_D053583 | abc_transfer_mesh | 0 | 2021-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 6045 | y | absent | - | 6.5 |
| auto_pasc_D053583 | abc_transfer_mesh | 6 | 2021-04-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 6215 | y | ranked | 29 | 6.7 |
| auto_pasc_D053583 | abc_transfer_mesh | 12 | 2020-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 6315 | y | ranked | 60 | 7.0 |
| auto_pasc_D053583 | abc_transfer_mesh | 24 | 2019-10-01 | 2021-10-01 | 2021-10-01 | 2021-06-28 | 6186 | y | ranked | 95 | 3.8 |
| auto_pasc_D000071199 | popularity_mesh | 0 | 2021-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 6255 | y | absent | - | 0.4 |
| auto_pasc_D000071199 | popularity_mesh | 6 | 2021-01-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 6551 | y | ranked | 243 | 0.4 |
| auto_pasc_D000071199 | popularity_mesh | 12 | 2020-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 6366 | y | ranked | 406 | 0.4 |
| auto_pasc_D000071199 | popularity_mesh | 24 | 2019-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 6318 | y | ranked | 557 | 0.4 |
| auto_pasc_D000071199 | popularity_transfer_mesh | 0 | 2021-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 5028 | y | absent | - | 1.0 |
| auto_pasc_D000071199 | popularity_transfer_mesh | 6 | 2021-01-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 5043 | y | ranked | 218 | 0.7 |
| auto_pasc_D000071199 | popularity_transfer_mesh | 12 | 2020-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 4839 | y | ranked | 326 | 0.7 |
| auto_pasc_D000071199 | popularity_transfer_mesh | 24 | 2019-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 4565 | y | ranked | 445 | 0.7 |
| auto_pasc_D000071199 | abc_transfer_mesh | 0 | 2021-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 6126 | y | absent | - | 6.0 |
| auto_pasc_D000071199 | abc_transfer_mesh | 6 | 2021-01-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 6312 | y | ranked | 230 | 5.2 |
| auto_pasc_D000071199 | abc_transfer_mesh | 12 | 2020-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 6311 | y | ranked | 313 | 5.7 |
| auto_pasc_D000071199 | abc_transfer_mesh | 24 | 2019-07-15 | 2021-07-15 | 2021-07-15 | 2021-04-16 | 6156 | y | ranked | 482 | 3.8 |
| auto_pasc_D000956 | popularity_mesh | 0 | 2021-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 6045 | y | absent | - | 0.4 |
| auto_pasc_D000956 | popularity_mesh | 6 | 2021-06-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 6329 | y | ranked | 3 | 0.4 |
| auto_pasc_D000956 | popularity_mesh | 12 | 2020-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 6228 | y | ranked | 5 | 0.4 |
| auto_pasc_D000956 | popularity_mesh | 24 | 2019-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 6318 | y | ranked | 21 | 0.4 |
| auto_pasc_D000956 | popularity_transfer_mesh | 0 | 2021-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 4991 | y | absent | - | 0.8 |
| auto_pasc_D000956 | popularity_transfer_mesh | 6 | 2021-06-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 5057 | y | ranked | 1 | 0.8 |
| auto_pasc_D000956 | popularity_transfer_mesh | 12 | 2020-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 5038 | y | ranked | 3 | 0.8 |
| auto_pasc_D000956 | popularity_transfer_mesh | 24 | 2019-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 4618 | y | ranked | 17 | 0.6 |
| auto_pasc_D000956 | abc_transfer_mesh | 0 | 2021-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 6018 | y | absent | - | 7.8 |
| auto_pasc_D000956 | abc_transfer_mesh | 6 | 2021-06-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 6166 | y | ranked | 3 | 6.0 |
| auto_pasc_D000956 | abc_transfer_mesh | 12 | 2020-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 6340 | y | ranked | 10 | 7.7 |
| auto_pasc_D000956 | abc_transfer_mesh | 24 | 2019-12-02 | 2021-12-02 | 2021-12-02 | 2021-06-02 | 6207 | y | ranked | 35 | 3.7 |
| auto_pasc_D000086782 | popularity_mesh | 0 | 2023-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 5940 | y | absent | - | 0.4 |
| auto_pasc_D000086782 | popularity_mesh | 6 | 2022-09-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 5972 | y | absent | - | 0.4 |
| auto_pasc_D000086782 | popularity_mesh | 12 | 2022-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 6165 | y | absent | - | 0.4 |
| auto_pasc_D000086782 | popularity_mesh | 24 | 2021-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 6452 | y | ranked | 33 | 0.4 |
| auto_pasc_D000086782 | popularity_transfer_mesh | 0 | 2023-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 4837 | y | absent | - | 1.0 |
| auto_pasc_D000086782 | popularity_transfer_mesh | 6 | 2022-09-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 4915 | y | absent | - | 1.0 |
| auto_pasc_D000086782 | popularity_transfer_mesh | 12 | 2022-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 4973 | y | absent | - | 1.0 |
| auto_pasc_D000086782 | popularity_transfer_mesh | 24 | 2021-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 5046 | y | ranked | 8 | 0.9 |
| auto_pasc_D000086782 | abc_transfer_mesh | 0 | 2023-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 5655 | y | absent | - | 7.6 |
| auto_pasc_D000086782 | abc_transfer_mesh | 6 | 2022-09-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 5811 | y | absent | - | 7.4 |
| auto_pasc_D000086782 | abc_transfer_mesh | 12 | 2022-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 5928 | y | absent | - | 7.2 |
| auto_pasc_D000086782 | abc_transfer_mesh | 24 | 2021-03-09 | 2023-03-09 | 2023-03-09 | 2021-10-21 | 6245 | y | ranked | 151 | 5.8 |
| auto_pasc_D000935 | popularity_mesh | 0 | 2021-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 6406 | y | absent | - | 0.4 |
| auto_pasc_D000935 | popularity_mesh | 6 | 2020-10-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 6279 | y | ranked | 424 | 0.4 |
| auto_pasc_D000935 | popularity_mesh | 12 | 2020-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 6443 | y | ranked | 507 | 0.4 |
| auto_pasc_D000935 | popularity_mesh | 24 | 2019-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 6318 | y | ranked | 536 | 0.5 |
| auto_pasc_D000935 | popularity_transfer_mesh | 0 | 2021-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 5051 | y | absent | - | 0.8 |
| auto_pasc_D000935 | popularity_transfer_mesh | 6 | 2020-10-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 4967 | y | ranked | 254 | 0.7 |
| auto_pasc_D000935 | popularity_transfer_mesh | 12 | 2020-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 4685 | y | ranked | 395 | 1.7 |
| auto_pasc_D000935 | popularity_transfer_mesh | 24 | 2019-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 4537 | y | ranked | 442 | 0.6 |
| auto_pasc_D000935 | abc_transfer_mesh | 0 | 2021-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 6215 | y | absent | - | 5.7 |
| auto_pasc_D000935 | abc_transfer_mesh | 6 | 2020-10-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 6315 | y | ranked | 236 | 6.9 |
| auto_pasc_D000935 | abc_transfer_mesh | 12 | 2020-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 6248 | y | ranked | 512 | 4.5 |
| auto_pasc_D000935 | abc_transfer_mesh | 24 | 2019-04-01 | 2021-04-01 | 2021-04-01 | 2021-01-01 | 6119 | y | ranked | 626 | 3.7 |
| auto_pasc_D000928 | popularity_mesh | 0 | 2021-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 6117 | y | absent | - | 0.4 |
| auto_pasc_D000928 | popularity_mesh | 6 | 2021-04-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 6406 | y | ranked | 17 | 0.4 |
| auto_pasc_D000928 | popularity_mesh | 12 | 2020-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 6279 | y | ranked | 26 | 0.4 |
| auto_pasc_D000928 | popularity_mesh | 24 | 2019-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 6318 | y | ranked | 53 | 0.4 |
| auto_pasc_D000928 | popularity_transfer_mesh | 0 | 2021-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 4991 | y | absent | - | 0.9 |
| auto_pasc_D000928 | popularity_transfer_mesh | 6 | 2021-04-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 5051 | y | ranked | 2 | 0.9 |
| auto_pasc_D000928 | popularity_transfer_mesh | 12 | 2020-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 4967 | y | ranked | 3 | 1.0 |
| auto_pasc_D000928 | popularity_transfer_mesh | 24 | 2019-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 4596 | y | ranked | 10 | 0.7 |
| auto_pasc_D000928 | abc_transfer_mesh | 0 | 2021-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 6053 | y | absent | - | 6.5 |
| auto_pasc_D000928 | abc_transfer_mesh | 6 | 2021-04-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 6224 | y | ranked | 11 | 5.9 |
| auto_pasc_D000928 | abc_transfer_mesh | 12 | 2020-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 6329 | y | ranked | 18 | 7.5 |
| auto_pasc_D000928 | abc_transfer_mesh | 24 | 2019-10-09 | 2021-10-09 | 2021-10-09 | 2021-06-01 | 6191 | y | ranked | 25 | 4.8 |
| auto_pasc_D005947 | popularity_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 6358 | y | absent | - | 0.4 |
| auto_pasc_D005947 | popularity_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 6252 | y | ranked | 155 | 0.4 |
| auto_pasc_D005947 | popularity_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 6435 | y | ranked | 216 | 0.4 |
| auto_pasc_D005947 | popularity_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 6318 | y | ranked | 235 | 0.4 |
| auto_pasc_D005947 | popularity_transfer_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 5045 | y | absent | - | 0.8 |
| auto_pasc_D005947 | popularity_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 4998 | y | ranked | 208 | 0.8 |
| auto_pasc_D005947 | popularity_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 4737 | y | ranked | 283 | 0.8 |
| auto_pasc_D005947 | popularity_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 4545 | y | ranked | 278 | 0.6 |
| auto_pasc_D005947 | abc_transfer_mesh | 0 | 2021-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 6187 | y | absent | - | 5.9 |
| auto_pasc_D005947 | abc_transfer_mesh | 6 | 2020-11-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 6316 | y | ranked | 128 | 7.6 |
| auto_pasc_D005947 | abc_transfer_mesh | 12 | 2020-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 6276 | y | ranked | 179 | 4.8 |
| auto_pasc_D005947 | abc_transfer_mesh | 24 | 2019-05-01 | 2021-05-01 | 2021-05-01 | 2021-01-21 | 6129 | y | ranked | 168 | 3.8 |
| auto_pasc_D006442 | popularity_mesh | 0 | 2022-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 6008 | y | absent | - | 0.4 |
| auto_pasc_D006442 | popularity_mesh | 6 | 2022-02-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 6187 | y | absent | - | 0.4 |
| auto_pasc_D006442 | popularity_mesh | 12 | 2021-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 6212 | y | absent | - | 0.4 |
| auto_pasc_D006442 | popularity_mesh | 24 | 2020-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 6319 | y | ranked | 466 | 0.4 |
| auto_pasc_D006442 | popularity_transfer_mesh | 0 | 2022-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 4934 | y | absent | - | 1.0 |
| auto_pasc_D006442 | popularity_transfer_mesh | 6 | 2022-02-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 4972 | y | absent | - | 0.8 |
| auto_pasc_D006442 | popularity_transfer_mesh | 12 | 2021-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 5018 | y | absent | - | 0.9 |
| auto_pasc_D006442 | popularity_transfer_mesh | 24 | 2020-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 4868 | y | ranked | 149 | 0.8 |
| auto_pasc_D006442 | abc_transfer_mesh | 0 | 2022-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 5827 | y | absent | - | 7.4 |
| auto_pasc_D006442 | abc_transfer_mesh | 6 | 2022-02-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 5932 | y | absent | - | 6.8 |
| auto_pasc_D006442 | abc_transfer_mesh | 12 | 2021-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 6092 | y | absent | - | 7.1 |
| auto_pasc_D006442 | abc_transfer_mesh | 24 | 2020-08-01 | 2022-08-01 | 2022-08-01 | 2021-01-25 | 6280 | y | ranked | 163 | 6.2 |
| auto_pasc_D008070 | popularity_mesh | 0 | 2022-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 6075 | y | absent | - | 0.4 |
| auto_pasc_D008070 | popularity_mesh | 6 | 2021-12-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 6045 | y | ranked | 7 | 0.4 |
| auto_pasc_D008070 | popularity_mesh | 12 | 2021-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 6329 | y | ranked | 15 | 0.4 |
| auto_pasc_D008070 | popularity_mesh | 24 | 2020-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 6401 | y | ranked | 43 | 0.4 |
| auto_pasc_D008070 | popularity_transfer_mesh | 0 | 2022-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 4946 | y | absent | - | 1.0 |
| auto_pasc_D008070 | popularity_transfer_mesh | 6 | 2021-12-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 4991 | y | ranked | 12 | 0.8 |
| auto_pasc_D008070 | popularity_transfer_mesh | 12 | 2021-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 5057 | y | ranked | 32 | 0.8 |
| auto_pasc_D008070 | popularity_transfer_mesh | 24 | 2020-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 4778 | y | ranked | 60 | 0.7 |
| auto_pasc_D008070 | abc_transfer_mesh | 0 | 2022-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 5881 | y | absent | - | 6.9 |
| auto_pasc_D008070 | abc_transfer_mesh | 6 | 2021-12-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 6031 | y | ranked | 12 | 7.1 |
| auto_pasc_D008070 | abc_transfer_mesh | 12 | 2021-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 6180 | y | ranked | 32 | 6.2 |
| auto_pasc_D008070 | abc_transfer_mesh | 24 | 2020-06-24 | 2022-06-24 | 2022-06-24 | 2022-03-28 | 6318 | y | ranked | 84 | 6.1 |
| auto_pasc_D001798 | popularity_mesh | 0 | 2022-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 6253 | y | absent | - | 0.4 |
| auto_pasc_D001798 | popularity_mesh | 6 | 2021-07-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 6255 | y | absent | - | 0.5 |
| auto_pasc_D001798 | popularity_mesh | 12 | 2021-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 6551 | y | absent | - | 0.4 |
| auto_pasc_D001798 | popularity_mesh | 24 | 2020-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 6452 | y | absent | - | 0.4 |
| auto_pasc_D001798 | popularity_transfer_mesh | 0 | 2022-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 4983 | y | absent | - | 0.9 |
| auto_pasc_D001798 | popularity_transfer_mesh | 6 | 2021-07-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 5028 | y | ranked | 129 | 0.8 |
| auto_pasc_D001798 | popularity_transfer_mesh | 12 | 2021-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 5043 | y | ranked | 244 | 0.7 |
| auto_pasc_D001798 | popularity_transfer_mesh | 24 | 2020-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 4624 | y | ranked | 394 | 0.6 |
| auto_pasc_D001798 | abc_transfer_mesh | 0 | 2022-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 5992 | y | absent | - | 6.7 |
| auto_pasc_D001798 | abc_transfer_mesh | 6 | 2021-07-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 6132 | y | ranked | 48 | 6.0 |
| auto_pasc_D001798 | abc_transfer_mesh | 12 | 2021-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 6320 | y | ranked | 106 | 6.7 |
| auto_pasc_D001798 | abc_transfer_mesh | 24 | 2020-01-25 | 2022-01-25 | 2022-01-25 | 2021-12-10 | 6234 | y | ranked | 180 | 3.8 |
| auto_pasc_D005340 | popularity_mesh | 0 | 2022-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 6253 | y | absent | - | 0.4 |
| auto_pasc_D005340 | popularity_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 6255 | y | absent | - | 0.4 |
| auto_pasc_D005340 | popularity_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 6551 | y | ranked | 164 | 0.4 |
| auto_pasc_D005340 | popularity_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 6452 | y | ranked | 523 | 0.4 |
| auto_pasc_D005340 | popularity_transfer_mesh | 0 | 2022-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 4983 | y | absent | - | 0.9 |
| auto_pasc_D005340 | popularity_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 5028 | y | absent | - | 0.8 |
| auto_pasc_D005340 | popularity_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 5043 | y | ranked | 127 | 0.7 |
| auto_pasc_D005340 | popularity_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 4624 | y | ranked | 600 | 0.6 |
| auto_pasc_D005340 | abc_transfer_mesh | 0 | 2022-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 5969 | y | absent | - | 6.4 |
| auto_pasc_D005340 | abc_transfer_mesh | 6 | 2021-07-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 6115 | y | absent | - | 5.9 |
| auto_pasc_D005340 | abc_transfer_mesh | 12 | 2021-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 6292 | y | ranked | 78 | 5.2 |
| auto_pasc_D005340 | abc_transfer_mesh | 24 | 2020-01-01 | 2022-01-01 | 2022-01-01 | 2021-06-01 | 6213 | y | ranked | 479 | 3.8 |
| auto_pasc_D000090983 | popularity_mesh | 0 | 2021-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 6117 | y | absent | - | 0.4 |
| auto_pasc_D000090983 | popularity_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 6406 | y | ranked | 1535 | 0.4 |
| auto_pasc_D000090983 | popularity_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 6279 | y | absent | - | 0.4 |
| auto_pasc_D000090983 | popularity_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 6318 | y | absent | - | 0.4 |
| auto_pasc_D000090983 | popularity_transfer_mesh | 0 | 2021-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 4991 | y | absent | - | 0.8 |
| auto_pasc_D000090983 | popularity_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 5051 | y | ranked | 227 | 0.8 |
| auto_pasc_D000090983 | popularity_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 4967 | y | ranked | 1345 | 0.7 |
| auto_pasc_D000090983 | popularity_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 4596 | y | absent | - | 0.6 |
| auto_pasc_D000090983 | abc_transfer_mesh | 0 | 2021-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 6066 | y | absent | - | 6.6 |
| auto_pasc_D000090983 | abc_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 6235 | y | ranked | 408 | 6.2 |
| auto_pasc_D000090983 | abc_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 6343 | y | ranked | 1718 | 7.2 |
| auto_pasc_D000090983 | abc_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-07-20 | 6196 | y | absent | - | 3.7 |
| auto_pasc_D000090985 | popularity_mesh | 0 | 2021-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 6117 | y | absent | - | 0.4 |
| auto_pasc_D000090985 | popularity_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 6406 | y | ranked | 3315 | 0.4 |
| auto_pasc_D000090985 | popularity_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 6279 | y | absent | - | 0.5 |
| auto_pasc_D000090985 | popularity_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 6318 | y | absent | - | 0.4 |
| auto_pasc_D000090985 | popularity_transfer_mesh | 0 | 2021-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 4991 | y | absent | - | 0.9 |
| auto_pasc_D000090985 | popularity_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 5051 | y | ranked | 407 | 0.8 |
| auto_pasc_D000090985 | popularity_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 4967 | y | ranked | 4055 | 0.8 |
| auto_pasc_D000090985 | popularity_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 4596 | y | absent | - | 0.6 |
| auto_pasc_D000090985 | abc_transfer_mesh | 0 | 2021-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 6066 | y | absent | - | 6.7 |
| auto_pasc_D000090985 | abc_transfer_mesh | 6 | 2021-04-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 6235 | y | ranked | 669 | 5.7 |
| auto_pasc_D000090985 | abc_transfer_mesh | 12 | 2020-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 6343 | y | ranked | 5322 | 7.3 |
| auto_pasc_D000090985 | abc_transfer_mesh | 24 | 2019-10-27 | 2021-10-27 | 2021-10-27 | 2021-05-25 | 6196 | y | absent | - | 3.8 |
| auto_pasc_D003562 | popularity_mesh | 0 | 2022-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 5856 | y | absent | - | 0.4 |
| auto_pasc_D003562 | popularity_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6075 | y | ranked | 358 | 0.4 |
| auto_pasc_D003562 | popularity_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6045 | y | ranked | 870 | 0.4 |
| auto_pasc_D003562 | popularity_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6228 | y | ranked | 1584 | 0.4 |
| auto_pasc_D003562 | popularity_transfer_mesh | 0 | 2022-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 4872 | y | absent | - | 0.9 |
| auto_pasc_D003562 | popularity_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 4946 | y | ranked | 60 | 0.9 |
| auto_pasc_D003562 | popularity_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 4991 | y | ranked | 328 | 0.8 |
| auto_pasc_D003562 | popularity_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 5038 | y | ranked | 1347 | 0.8 |
| auto_pasc_D003562 | abc_transfer_mesh | 0 | 2022-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 5728 | y | absent | - | 9.0 |
| auto_pasc_D003562 | abc_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 5880 | y | ranked | 167 | 7.1 |
| auto_pasc_D003562 | abc_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6031 | y | ranked | 347 | 6.8 |
| auto_pasc_D003562 | abc_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6358 | y | ranked | 1064 | 8.3 |
| auto_pasc_D006898 | popularity_mesh | 0 | 2022-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 5856 | y | absent | - | 0.4 |
| auto_pasc_D006898 | popularity_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6075 | y | ranked | 588 | 0.4 |
| auto_pasc_D006898 | popularity_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6045 | y | ranked | 1701 | 0.5 |
| auto_pasc_D006898 | popularity_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6228 | y | ranked | 6198 | 0.4 |
| auto_pasc_D006898 | popularity_transfer_mesh | 0 | 2022-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 4872 | y | absent | - | 0.9 |
| auto_pasc_D006898 | popularity_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 4946 | y | ranked | 71 | 0.9 |
| auto_pasc_D006898 | popularity_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 4991 | y | ranked | 391 | 0.8 |
| auto_pasc_D006898 | popularity_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 5038 | y | ranked | 1670 | 0.7 |
| auto_pasc_D006898 | abc_transfer_mesh | 0 | 2022-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 5728 | y | absent | - | 7.3 |
| auto_pasc_D006898 | abc_transfer_mesh | 6 | 2022-06-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 5880 | y | ranked | 267 | 6.9 |
| auto_pasc_D006898 | abc_transfer_mesh | 12 | 2021-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6031 | y | ranked | 524 | 6.7 |
| auto_pasc_D006898 | abc_transfer_mesh | 24 | 2020-12-23 | 2022-12-23 | 2022-12-23 | 2022-07-02 | 6358 | y | ranked | 1508 | 8.2 |
| auto_pasc_D008055 | popularity_mesh | 0 | 2022-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 5972 | y | absent | - | 0.5 |
| auto_pasc_D008055 | popularity_mesh | 6 | 2022-03-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 6165 | y | absent | - | 0.4 |
| auto_pasc_D008055 | popularity_mesh | 12 | 2021-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 6178 | y | ranked | 41 | 1.4 |
| auto_pasc_D008055 | popularity_mesh | 24 | 2020-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 6305 | y | ranked | 96 | 0.4 |
| auto_pasc_D008055 | popularity_transfer_mesh | 0 | 2022-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 4915 | y | absent | - | 0.9 |
| auto_pasc_D008055 | popularity_transfer_mesh | 6 | 2022-03-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 4973 | y | absent | - | 1.1 |
| auto_pasc_D008055 | popularity_transfer_mesh | 12 | 2021-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 5020 | y | ranked | 59 | 0.9 |
| auto_pasc_D008055 | popularity_transfer_mesh | 24 | 2020-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 4927 | y | ranked | 218 | 0.7 |
| auto_pasc_D008055 | abc_transfer_mesh | 0 | 2022-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 5811 | y | absent | - | 7.4 |
| auto_pasc_D008055 | abc_transfer_mesh | 6 | 2022-03-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 5928 | y | absent | - | 7.0 |
| auto_pasc_D008055 | abc_transfer_mesh | 12 | 2021-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 6089 | y | ranked | 10 | 7.2 |
| auto_pasc_D008055 | abc_transfer_mesh | 24 | 2020-09-09 | 2022-09-09 | 2022-09-09 | 2022-01-01 | 6322 | y | ranked | 93 | 7.0 |
| auto_pasc_D000577 | popularity_mesh | 0 | 2021-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 6212 | y | absent | - | 0.4 |
| auto_pasc_D000577 | popularity_mesh | 6 | 2021-02-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 6506 | y | ranked | 78 | 0.4 |
| auto_pasc_D000577 | popularity_mesh | 12 | 2020-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 6319 | y | ranked | 332 | 0.4 |
| auto_pasc_D000577 | popularity_mesh | 24 | 2019-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 6318 | y | ranked | 389 | 0.4 |
| auto_pasc_D000577 | popularity_transfer_mesh | 0 | 2021-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 5018 | y | absent | - | 0.9 |
| auto_pasc_D000577 | popularity_transfer_mesh | 6 | 2021-02-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 5050 | y | ranked | 38 | 0.8 |
| auto_pasc_D000577 | popularity_transfer_mesh | 12 | 2020-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 4868 | y | ranked | 154 | 0.7 |
| auto_pasc_D000577 | popularity_transfer_mesh | 24 | 2019-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 4571 | y | ranked | 572 | 0.6 |
| auto_pasc_D000577 | abc_transfer_mesh | 0 | 2021-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 6092 | y | absent | - | 7.2 |
| auto_pasc_D000577 | abc_transfer_mesh | 6 | 2021-02-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 6277 | y | ranked | 31 | 6.0 |
| auto_pasc_D000577 | abc_transfer_mesh | 12 | 2020-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 6280 | y | ranked | 100 | 7.4 |
| auto_pasc_D000577 | abc_transfer_mesh | 24 | 2019-08-01 | 2021-08-01 | 2021-08-01 | 2021-02-23 | 6159 | y | ranked | 353 | 5.8 |
| auto_pasc_D012313 | popularity_mesh | 0 | 2022-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 6165 | y | absent | - | 0.5 |
| auto_pasc_D012313 | popularity_mesh | 6 | 2021-09-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 6178 | y | absent | - | 0.5 |
| auto_pasc_D012313 | popularity_mesh | 12 | 2021-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 6452 | y | absent | - | 0.5 |
| auto_pasc_D012313 | popularity_mesh | 24 | 2020-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 6452 | y | ranked | 162 | 0.4 |
| auto_pasc_D012313 | popularity_transfer_mesh | 0 | 2022-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 4973 | y | absent | - | 0.9 |
| auto_pasc_D012313 | popularity_transfer_mesh | 6 | 2021-09-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 5020 | y | absent | - | 0.9 |
| auto_pasc_D012313 | popularity_transfer_mesh | 12 | 2021-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 5046 | y | absent | - | 0.8 |
| auto_pasc_D012313 | popularity_transfer_mesh | 24 | 2020-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 4662 | y | ranked | 154 | 0.7 |
| auto_pasc_D012313 | abc_transfer_mesh | 0 | 2022-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 5931 | y | absent | - | 7.2 |
| auto_pasc_D012313 | abc_transfer_mesh | 6 | 2021-09-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 6108 | y | absent | - | 7.1 |
| auto_pasc_D012313 | abc_transfer_mesh | 12 | 2021-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 6252 | y | absent | - | 5.8 |
| auto_pasc_D012313 | abc_transfer_mesh | 24 | 2020-03-24 | 2022-03-24 | 2022-03-24 | 2021-02-18 | 6250 | y | ranked | 170 | 4.8 |
| auto_pasc_D016753 | popularity_mesh | 0 | 2022-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 6253 | y | absent | - | 0.4 |
| auto_pasc_D016753 | popularity_mesh | 6 | 2021-07-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 6255 | y | absent | - | 0.4 |
| auto_pasc_D016753 | popularity_mesh | 12 | 2021-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 6551 | y | ranked | 16 | 0.4 |
| auto_pasc_D016753 | popularity_mesh | 24 | 2020-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 6452 | y | ranked | 52 | 0.4 |
| auto_pasc_D016753 | popularity_transfer_mesh | 0 | 2022-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 4983 | y | absent | - | 0.9 |
| auto_pasc_D016753 | popularity_transfer_mesh | 6 | 2021-07-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 5028 | y | absent | - | 0.8 |
| auto_pasc_D016753 | popularity_transfer_mesh | 12 | 2021-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 5043 | y | ranked | 43 | 0.8 |
| auto_pasc_D016753 | popularity_transfer_mesh | 24 | 2020-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 4624 | y | ranked | 98 | 0.7 |
| auto_pasc_D016753 | abc_transfer_mesh | 0 | 2022-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 5983 | y | absent | - | 6.7 |
| auto_pasc_D016753 | abc_transfer_mesh | 6 | 2021-07-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 6121 | y | absent | - | 6.5 |
| auto_pasc_D016753 | abc_transfer_mesh | 12 | 2021-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 6306 | y | ranked | 13 | 8.0 |
| auto_pasc_D016753 | abc_transfer_mesh | 24 | 2020-01-07 | 2022-01-07 | 2022-01-07 | 2021-03-31 | 6230 | y | ranked | 40 | 4.2 |
| auto_pasc_D042461 | popularity_mesh | 0 | 2021-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 6329 | y | absent | - | 0.5 |
| auto_pasc_D042461 | popularity_mesh | 6 | 2020-12-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 6228 | y | ranked | 316 | 0.5 |
| auto_pasc_D042461 | popularity_mesh | 12 | 2020-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 6401 | y | ranked | 388 | 0.5 |
| auto_pasc_D042461 | popularity_mesh | 24 | 2019-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 6318 | y | ranked | 429 | 0.5 |
| auto_pasc_D042461 | popularity_transfer_mesh | 0 | 2021-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 5057 | y | absent | - | 0.9 |
| auto_pasc_D042461 | popularity_transfer_mesh | 6 | 2020-12-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 5038 | y | ranked | 272 | 0.8 |
| auto_pasc_D042461 | popularity_transfer_mesh | 12 | 2020-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 4778 | y | ranked | 411 | 0.7 |
| auto_pasc_D042461 | popularity_transfer_mesh | 24 | 2019-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 4557 | y | ranked | 397 | 0.8 |
| auto_pasc_D042461 | abc_transfer_mesh | 0 | 2021-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 6184 | y | absent | - | 7.0 |
| auto_pasc_D042461 | abc_transfer_mesh | 6 | 2020-12-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 6361 | y | ranked | 179 | 9.8 |
| auto_pasc_D042461 | abc_transfer_mesh | 12 | 2020-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 6325 | y | ranked | 242 | 8.0 |
| auto_pasc_D042461 | abc_transfer_mesh | 24 | 2019-06-28 | 2021-06-28 | 2021-06-28 | 2021-04-13 | 6154 | y | ranked | 290 | 5.4 |
| auto_pasc_D002118 | popularity_mesh | 0 | 2022-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 6008 | y | ranked | 12 | 0.6 |
| auto_pasc_D002118 | popularity_mesh | 6 | 2022-02-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 6187 | y | ranked | 17 | 0.6 |
| auto_pasc_D002118 | popularity_mesh | 12 | 2021-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 6212 | y | ranked | 39 | 0.6 |
| auto_pasc_D002118 | popularity_mesh | 24 | 2020-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 6319 | y | ranked | 89 | 0.5 |
| auto_pasc_D002118 | popularity_transfer_mesh | 0 | 2022-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 4934 | y | ranked | 4 | 1.2 |
| auto_pasc_D002118 | popularity_transfer_mesh | 6 | 2022-02-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 4972 | y | ranked | 9 | 1.1 |
| auto_pasc_D002118 | popularity_transfer_mesh | 12 | 2021-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 5018 | y | ranked | 29 | 1.1 |
| auto_pasc_D002118 | popularity_transfer_mesh | 24 | 2020-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 4868 | y | ranked | 72 | 1.0 |
| auto_pasc_D002118 | abc_transfer_mesh | 0 | 2022-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 5840 | y | ranked | 4 | 10.7 |
| auto_pasc_D002118 | abc_transfer_mesh | 6 | 2022-02-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 5946 | y | ranked | 7 | 11.1 |
| auto_pasc_D002118 | abc_transfer_mesh | 12 | 2021-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 6114 | y | ranked | 20 | 7.9 |
| auto_pasc_D002118 | abc_transfer_mesh | 24 | 2020-08-27 | 2022-08-27 | 2022-08-27 | 2022-08-09 | 6321 | y | ranked | 69 | 8.7 |
| auto_pasc_D003165 | popularity_mesh | 0 | 2023-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 5888 | y | absent | - | 0.6 |
| auto_pasc_D003165 | popularity_mesh | 6 | 2022-11-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 5879 | y | absent | - | 0.5 |
| auto_pasc_D003165 | popularity_mesh | 12 | 2022-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 6105 | y | absent | - | 0.5 |
| auto_pasc_D003165 | popularity_mesh | 24 | 2021-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 6358 | y | absent | - | 0.5 |
| auto_pasc_D003165 | popularity_transfer_mesh | 0 | 2023-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 4809 | y | absent | - | 1.2 |
| auto_pasc_D003165 | popularity_transfer_mesh | 6 | 2022-11-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 4876 | y | absent | - | 1.1 |
| auto_pasc_D003165 | popularity_transfer_mesh | 12 | 2022-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 4955 | y | absent | - | 1.1 |
| auto_pasc_D003165 | popularity_transfer_mesh | 24 | 2021-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 5045 | y | ranked | 72 | 1.0 |
| auto_pasc_D003165 | abc_transfer_mesh | 0 | 2023-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 5617 | y | absent | - | 9.4 |
| auto_pasc_D003165 | abc_transfer_mesh | 6 | 2022-11-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 5745 | y | absent | - | 9.5 |
| auto_pasc_D003165 | abc_transfer_mesh | 12 | 2022-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 5890 | y | absent | - | 8.6 |
| auto_pasc_D003165 | abc_transfer_mesh | 24 | 2021-05-11 | 2023-05-11 | 2023-05-11 | 2022-02-17 | 6198 | y | ranked | 43 | 7.0 |
| auto_pasc_D011480 | popularity_mesh | 0 | 2023-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 5917 | y | absent | - | 0.7 |
| auto_pasc_D011480 | popularity_mesh | 6 | 2022-10-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 5929 | y | absent | - | 0.6 |
| auto_pasc_D011480 | popularity_mesh | 12 | 2022-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 6136 | y | absent | - | 0.5 |
| auto_pasc_D011480 | popularity_mesh | 24 | 2021-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 6406 | y | ranked | 32 | 0.5 |
| auto_pasc_D011480 | popularity_transfer_mesh | 0 | 2023-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 4827 | y | absent | - | 1.2 |
| auto_pasc_D011480 | popularity_transfer_mesh | 6 | 2022-10-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 4902 | y | absent | - | 1.2 |
| auto_pasc_D011480 | popularity_transfer_mesh | 12 | 2022-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 4964 | y | absent | - | 1.1 |
| auto_pasc_D011480 | popularity_transfer_mesh | 24 | 2021-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 5051 | y | ranked | 7 | 0.9 |
| auto_pasc_D011480 | abc_transfer_mesh | 0 | 2023-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 5644 | y | absent | - | 10.5 |
| auto_pasc_D011480 | abc_transfer_mesh | 6 | 2022-10-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 5789 | y | absent | - | 8.9 |
| auto_pasc_D011480 | abc_transfer_mesh | 12 | 2022-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 5917 | y | absent | - | 8.2 |
| auto_pasc_D011480 | abc_transfer_mesh | 24 | 2021-04-28 | 2023-04-28 | 2023-04-28 | 2021-04-02 | 6236 | y | ranked | 35 | 7.4 |
| auto_pasc_D015164 | popularity_mesh | 0 | 2022-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 5856 | y | absent | - | 0.5 |
| auto_pasc_D015164 | popularity_mesh | 6 | 2022-06-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 6075 | y | absent | - | 0.5 |
| auto_pasc_D015164 | popularity_mesh | 12 | 2021-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 6045 | y | absent | - | 0.5 |
| auto_pasc_D015164 | popularity_mesh | 24 | 2020-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 6228 | y | ranked | 97 | 0.5 |
| auto_pasc_D015164 | popularity_transfer_mesh | 0 | 2022-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 4872 | y | absent | - | 1.1 |
| auto_pasc_D015164 | popularity_transfer_mesh | 6 | 2022-06-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 4946 | y | absent | - | 1.0 |
| auto_pasc_D015164 | popularity_transfer_mesh | 12 | 2021-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 4991 | y | absent | - | 1.0 |
| auto_pasc_D015164 | popularity_transfer_mesh | 24 | 2020-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 5038 | y | ranked | 194 | 0.9 |
| auto_pasc_D015164 | abc_transfer_mesh | 0 | 2022-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 5725 | y | absent | - | 9.1 |
| auto_pasc_D015164 | abc_transfer_mesh | 6 | 2022-06-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 5870 | y | absent | - | 8.3 |
| auto_pasc_D015164 | abc_transfer_mesh | 12 | 2021-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 6021 | y | absent | - | 8.4 |
| auto_pasc_D015164 | abc_transfer_mesh | 24 | 2020-12-07 | 2022-12-07 | 2022-12-07 | 2021-10-29 | 6344 | y | ranked | 102 | 9.7 |
| auto_pasc_D016328 | popularity_mesh | 0 | 2022-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 6105 | y | absent | - | 0.5 |
| auto_pasc_D016328 | popularity_mesh | 6 | 2021-11-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 6077 | y | absent | - | 0.5 |
| auto_pasc_D016328 | popularity_mesh | 12 | 2021-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 6358 | y | ranked | 38 | 0.5 |
| auto_pasc_D016328 | popularity_mesh | 24 | 2020-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 6435 | y | ranked | 111 | 0.5 |
| auto_pasc_D016328 | popularity_transfer_mesh | 0 | 2022-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 4955 | y | absent | - | 1.1 |
| auto_pasc_D016328 | popularity_transfer_mesh | 6 | 2021-11-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 4987 | y | absent | - | 1.0 |
| auto_pasc_D016328 | popularity_transfer_mesh | 12 | 2021-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 5045 | y | ranked | 45 | 1.0 |
| auto_pasc_D016328 | popularity_transfer_mesh | 24 | 2020-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 4737 | y | ranked | 129 | 1.7 |
| auto_pasc_D016328 | abc_transfer_mesh | 0 | 2022-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 5890 | y | absent | - | 8.8 |
| auto_pasc_D016328 | abc_transfer_mesh | 6 | 2021-11-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 6040 | y | absent | - | 8.2 |
| auto_pasc_D016328 | abc_transfer_mesh | 12 | 2021-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 6199 | y | ranked | 32 | 7.4 |
| auto_pasc_D016328 | abc_transfer_mesh | 24 | 2020-05-13 | 2022-05-13 | 2022-05-13 | 2021-08-14 | 6297 | y | ranked | 122 | 6.3 |
| auto_pasc_D016875 | popularity_mesh | 0 | 2022-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 6253 | y | absent | - | 0.5 |
| auto_pasc_D016875 | popularity_mesh | 6 | 2021-07-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 6255 | y | absent | - | 0.5 |
| auto_pasc_D016875 | popularity_mesh | 12 | 2021-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 6551 | y | ranked | 306 | 0.5 |
| auto_pasc_D016875 | popularity_mesh | 24 | 2020-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 6452 | y | ranked | 357 | 0.5 |
| auto_pasc_D016875 | popularity_transfer_mesh | 0 | 2022-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 4983 | y | absent | - | 1.1 |
| auto_pasc_D016875 | popularity_transfer_mesh | 6 | 2021-07-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 5028 | y | absent | - | 0.9 |
| auto_pasc_D016875 | popularity_transfer_mesh | 12 | 2021-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 5043 | y | ranked | 798 | 0.9 |
| auto_pasc_D016875 | popularity_transfer_mesh | 24 | 2020-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 4624 | y | ranked | 1034 | 0.8 |
| auto_pasc_D016875 | abc_transfer_mesh | 0 | 2022-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 5986 | y | absent | - | 8.3 |
| auto_pasc_D016875 | abc_transfer_mesh | 6 | 2021-07-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 6126 | y | absent | - | 7.6 |
| auto_pasc_D016875 | abc_transfer_mesh | 12 | 2021-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 6312 | y | ranked | 308 | 6.6 |
| auto_pasc_D016875 | abc_transfer_mesh | 24 | 2020-01-13 | 2022-01-13 | 2022-01-13 | 2021-02-13 | 6233 | y | ranked | 327 | 6.0 |
