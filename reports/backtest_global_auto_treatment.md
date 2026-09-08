# Backtest 2026-09-08T19:43:18Z

methods: treat_transfer_global, popularity_transfer_global; offsets in months before the anchor; anchor = first-link

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| popularity_transfer_global@6m | 40 | 0.0442 | 3 | 4 | 6 | 1000000000 |
| popularity_transfer_global@12m | 40 | 0.0253 | 2 | 5 | 6 | 1000000000 |
| popularity_transfer_global@24m | 40 | 0.0116 | 2 | 7 | 7 | 1000000000 |
| treat_transfer_global@6m | 40 | 0.0089 | 1 | 4 | 4 | 1000000000 |
| treat_transfer_global@12m | 40 | 0.0082 | 1 | 3 | 4 | 1000000000 |
| treat_transfer_global@24m | 40 | 0.002 | 0 | 1 | 5 | 1000000000 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| popularity_transfer_global@6m | 14 | 0.1262 | 3 | 4 | 6 | 1282 |
| popularity_transfer_global@12m | 14 | 0.0723 | 2 | 5 | 6 | 1000000000 |
| popularity_transfer_global@24m | 14 | 0.0331 | 2 | 7 | 7 | 229 |
| treat_transfer_global@6m | 14 | 0.0254 | 1 | 4 | 4 | 1000000000 |
| treat_transfer_global@12m | 14 | 0.0235 | 1 | 3 | 4 | 1000000000 |
| treat_transfer_global@24m | 14 | 0.0058 | 0 | 1 | 5 | 861 |

## Lead time (largest offset with rank <= 50)

| tag | treat_transfer_global | popularity_transfer_global |
|---|---|---|
| auto_pasc_D019438 | 24 | 24 |
| auto_pasc_D035683 | - | - |
| auto_pasc_D000911 | 6 | - |
| auto_pasc_D014815 | - | - |
| auto_pasc_D011392 | - | - |
| auto_pasc_D012333 | - | - |
| auto_pasc_D009570 | - | - |
| auto_pasc_D000086462 | - | - |
| auto_pasc_D004338 | - | - |
| auto_pasc_D006854 | - | 24 |
| auto_pasc_D007252 | - | - |
| auto_pasc_D010455 | 12 | 24 |
| auto_pasc_D009569 | - | - |
| auto_pasc_D010750 | - | - |
| auto_pasc_D053583 | - | - |
| auto_pasc_D000071199 | - | - |
| auto_pasc_D000956 | - | - |
| auto_pasc_D000086782 | - | - |
| auto_pasc_D000935 | - | - |
| auto_pasc_D000928 | - | - |
| auto_pasc_D005947 | - | 24 |
| auto_pasc_D006442 | - | - |
| auto_pasc_D008070 | - | 24 |
| auto_pasc_D001798 | - | - |
| auto_pasc_D005340 | - | - |
| auto_pasc_D000090983 | - | - |
| auto_pasc_D000090985 | - | - |
| auto_pasc_D003562 | - | - |
| auto_pasc_D006898 | - | - |
| auto_pasc_D008055 | 12 | 24 |
| auto_pasc_D000577 | - | - |
| auto_pasc_D012313 | - | - |
| auto_pasc_D016753 | - | - |
| auto_pasc_D042461 | - | - |
| auto_pasc_D002118 | - | 24 |
| auto_pasc_D003165 | - | - |
| auto_pasc_D011480 | - | - |
| auto_pasc_D015164 | - | - |
| auto_pasc_D016328 | - | - |
| auto_pasc_D016875 | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| auto_pasc_D019438 | treat_transfer_global | 6 | 2024-03-01 | 2024-09-01 | 2024-09-01 | 2021-02-02 | 2954 | y | ranked | 5 | 7.1 |
| auto_pasc_D019438 | treat_transfer_global | 12 | 2023-09-01 | 2024-09-01 | 2024-09-01 | 2021-02-02 | 2885 | y | ranked | 4 | 6.0 |
| auto_pasc_D019438 | treat_transfer_global | 24 | 2022-09-01 | 2024-09-01 | 2024-09-01 | 2021-02-02 | 2642 | y | ranked | 27 | 3.1 |
| auto_pasc_D019438 | popularity_transfer_global | 6 | 2024-03-01 | 2024-09-01 | 2024-09-01 | 2021-02-02 | 3685 | y | ranked | 2 | 0.1 |
| auto_pasc_D019438 | popularity_transfer_global | 12 | 2023-09-01 | 2024-09-01 | 2024-09-01 | 2021-02-02 | 3591 | y | ranked | 2 | 0.1 |
| auto_pasc_D019438 | popularity_transfer_global | 24 | 2022-09-01 | 2024-09-01 | 2024-09-01 | 2021-02-02 | 3281 | y | ranked | 8 | 0.1 |
| auto_pasc_D035683 | treat_transfer_global | 6 | 2020-10-06 | 2021-04-06 | - | 2021-04-06 | 1394 | n | absent | - | 0.7 |
| auto_pasc_D035683 | treat_transfer_global | 12 | 2020-04-06 | 2021-04-06 | - | 2021-04-06 | 751 | n | absent | - | 0.7 |
| auto_pasc_D035683 | treat_transfer_global | 24 | 2019-04-06 | 2021-04-06 | - | 2021-04-06 | 693 | n | absent | - | 0.9 |
| auto_pasc_D035683 | popularity_transfer_global | 6 | 2020-10-06 | 2021-04-06 | - | 2021-04-06 | 1827 | n | absent | - | 0.3 |
| auto_pasc_D035683 | popularity_transfer_global | 12 | 2020-04-06 | 2021-04-06 | - | 2021-04-06 | 1129 | n | absent | - | 0.2 |
| auto_pasc_D035683 | popularity_transfer_global | 24 | 2019-04-06 | 2021-04-06 | - | 2021-04-06 | 1055 | n | absent | - | 0.2 |
| auto_pasc_D000911 | treat_transfer_global | 6 | 2023-08-24 | 2024-02-24 | 2024-02-24 | 2021-03-17 | 2883 | y | ranked | 35 | 7.1 |
| auto_pasc_D000911 | treat_transfer_global | 12 | 2023-02-24 | 2024-02-24 | 2024-02-24 | 2021-03-17 | 2811 | y | ranked | 51 | 5.3 |
| auto_pasc_D000911 | treat_transfer_global | 24 | 2022-02-24 | 2024-02-24 | 2024-02-24 | 2021-03-17 | 2402 | y | ranked | 165 | 2.2 |
| auto_pasc_D000911 | popularity_transfer_global | 6 | 2023-08-24 | 2024-02-24 | 2024-02-24 | 2021-03-17 | 3585 | y | ranked | 51 | 0.2 |
| auto_pasc_D000911 | popularity_transfer_global | 12 | 2023-02-24 | 2024-02-24 | 2024-02-24 | 2021-03-17 | 3481 | y | ranked | 80 | 0.2 |
| auto_pasc_D000911 | popularity_transfer_global | 24 | 2022-02-24 | 2024-02-24 | 2024-02-24 | 2021-03-17 | 2995 | y | ranked | 229 | 0.1 |
| auto_pasc_D014815 | treat_transfer_global | 6 | 2020-08-22 | 2021-02-22 | - | 2021-02-22 | 1265 | n | absent | - | 1.0 |
| auto_pasc_D014815 | treat_transfer_global | 12 | 2020-02-22 | 2021-02-22 | - | 2021-02-22 | 717 | n | absent | - | 0.8 |
| auto_pasc_D014815 | treat_transfer_global | 24 | 2019-02-22 | 2021-02-22 | - | 2021-02-22 | 691 | n | absent | - | 0.7 |
| auto_pasc_D014815 | popularity_transfer_global | 6 | 2020-08-22 | 2021-02-22 | - | 2021-02-22 | 1691 | n | absent | - | 0.3 |
| auto_pasc_D014815 | popularity_transfer_global | 12 | 2020-02-22 | 2021-02-22 | - | 2021-02-22 | 1094 | n | absent | - | 0.2 |
| auto_pasc_D014815 | popularity_transfer_global | 24 | 2019-02-22 | 2021-02-22 | - | 2021-02-22 | 1053 | n | absent | - | 0.2 |
| auto_pasc_D011392 | treat_transfer_global | 6 | 2024-04-25 | 2024-10-25 | 2024-10-25 | 2021-12-09 | 2975 | y | ranked | 531 | 8.3 |
| auto_pasc_D011392 | treat_transfer_global | 12 | 2023-10-25 | 2024-10-25 | 2024-10-25 | 2021-12-09 | 2906 | y | ranked | 641 | 6.9 |
| auto_pasc_D011392 | treat_transfer_global | 24 | 2022-10-25 | 2024-10-25 | 2024-10-25 | 2021-12-09 | 2691 | y | ranked | 1246 | 3.9 |
| auto_pasc_D011392 | popularity_transfer_global | 6 | 2024-04-25 | 2024-10-25 | 2024-10-25 | 2021-12-09 | 3708 | y | ranked | 196 | 0.2 |
| auto_pasc_D011392 | popularity_transfer_global | 12 | 2023-10-25 | 2024-10-25 | 2024-10-25 | 2021-12-09 | 3631 | y | ranked | 232 | 0.1 |
| auto_pasc_D011392 | popularity_transfer_global | 24 | 2022-10-25 | 2024-10-25 | 2024-10-25 | 2021-12-09 | 3347 | y | ranked | 378 | 0.1 |
| auto_pasc_D012333 | treat_transfer_global | 6 | 2020-10-15 | 2021-04-15 | - | 2021-04-15 | 1439 | n | absent | - | 1.1 |
| auto_pasc_D012333 | treat_transfer_global | 12 | 2020-04-15 | 2021-04-15 | - | 2021-04-15 | 770 | n | absent | - | 0.7 |
| auto_pasc_D012333 | treat_transfer_global | 24 | 2019-04-15 | 2021-04-15 | - | 2021-04-15 | 693 | n | absent | - | 0.9 |
| auto_pasc_D012333 | popularity_transfer_global | 6 | 2020-10-15 | 2021-04-15 | - | 2021-04-15 | 1870 | n | absent | - | 0.2 |
| auto_pasc_D012333 | popularity_transfer_global | 12 | 2020-04-15 | 2021-04-15 | - | 2021-04-15 | 1154 | n | absent | - | 0.2 |
| auto_pasc_D012333 | popularity_transfer_global | 24 | 2019-04-15 | 2021-04-15 | - | 2021-04-15 | 1055 | n | absent | - | 0.2 |
| auto_pasc_D009570 | treat_transfer_global | 6 | 2021-06-09 | 2021-12-09 | - | 2021-12-09 | 2023 | y | absent | - | 0.9 |
| auto_pasc_D009570 | treat_transfer_global | 12 | 2020-12-09 | 2021-12-09 | - | 2021-12-09 | 1635 | y | absent | - | 0.9 |
| auto_pasc_D009570 | treat_transfer_global | 24 | 2019-12-09 | 2021-12-09 | - | 2021-12-09 | 703 | y | absent | - | 0.6 |
| auto_pasc_D009570 | popularity_transfer_global | 6 | 2021-06-09 | 2021-12-09 | - | 2021-12-09 | 2544 | y | absent | - | 0.2 |
| auto_pasc_D009570 | popularity_transfer_global | 12 | 2020-12-09 | 2021-12-09 | - | 2021-12-09 | 2077 | y | absent | - | 0.1 |
| auto_pasc_D009570 | popularity_transfer_global | 24 | 2019-12-09 | 2021-12-09 | - | 2021-12-09 | 1077 | y | absent | - | 0.1 |
| auto_pasc_D000086462 | treat_transfer_global | 6 | 2021-03-17 | 2021-09-17 | - | 2021-09-17 | 1857 | n | absent | - | 1.1 |
| auto_pasc_D000086462 | treat_transfer_global | 12 | 2020-09-17 | 2021-09-17 | - | 2021-09-17 | 1334 | n | absent | - | 0.8 |
| auto_pasc_D000086462 | treat_transfer_global | 24 | 2019-09-17 | 2021-09-17 | - | 2021-09-17 | 697 | n | absent | - | 0.6 |
| auto_pasc_D000086462 | popularity_transfer_global | 6 | 2021-03-17 | 2021-09-17 | - | 2021-09-17 | 2342 | n | absent | - | 0.2 |
| auto_pasc_D000086462 | popularity_transfer_global | 12 | 2020-09-17 | 2021-09-17 | - | 2021-09-17 | 1768 | n | absent | - | 0.2 |
| auto_pasc_D000086462 | popularity_transfer_global | 24 | 2019-09-17 | 2021-09-17 | - | 2021-09-17 | 1071 | n | absent | - | 0.2 |
| auto_pasc_D004338 | treat_transfer_global | 6 | 2020-07-01 | 2021-01-01 | - | 2021-01-01 | 1068 | n | absent | - | 0.7 |
| auto_pasc_D004338 | treat_transfer_global | 12 | 2020-01-01 | 2021-01-01 | - | 2021-01-01 | 705 | n | absent | - | 0.6 |
| auto_pasc_D004338 | treat_transfer_global | 24 | 2019-01-01 | 2021-01-01 | - | 2021-01-01 | 688 | n | absent | - | 0.6 |
| auto_pasc_D004338 | popularity_transfer_global | 6 | 2020-07-01 | 2021-01-01 | - | 2021-01-01 | 1486 | n | absent | - | 0.2 |
| auto_pasc_D004338 | popularity_transfer_global | 12 | 2020-01-01 | 2021-01-01 | - | 2021-01-01 | 1078 | n | absent | - | 0.1 |
| auto_pasc_D004338 | popularity_transfer_global | 24 | 2019-01-01 | 2021-01-01 | - | 2021-01-01 | 1049 | n | absent | - | 0.1 |
| auto_pasc_D006854 | treat_transfer_global | 6 | 2022-03-28 | 2022-09-29 | 2022-09-29 | 2021-07-01 | 2451 | y | absent | - | 2.0 |
| auto_pasc_D006854 | treat_transfer_global | 12 | 2021-09-28 | 2022-09-29 | 2022-09-29 | 2021-07-01 | 2217 | y | absent | - | 1.4 |
| auto_pasc_D006854 | treat_transfer_global | 24 | 2020-09-28 | 2022-09-29 | 2022-09-29 | 2021-07-01 | 1369 | y | ranked | 141 | 0.8 |
| auto_pasc_D006854 | popularity_transfer_global | 6 | 2022-03-28 | 2022-09-29 | 2022-09-29 | 2021-07-01 | 3048 | y | absent | - | 3.6 |
| auto_pasc_D006854 | popularity_transfer_global | 12 | 2021-09-28 | 2022-09-29 | 2022-09-29 | 2021-07-01 | 2775 | y | absent | - | 0.2 |
| auto_pasc_D006854 | popularity_transfer_global | 24 | 2020-09-28 | 2022-09-29 | 2022-09-29 | 2021-07-01 | 1809 | y | ranked | 7 | 0.1 |
| auto_pasc_D007252 | treat_transfer_global | 6 | 2021-02-03 | 2021-08-03 | - | 2021-08-03 | 1763 | n | absent | - | 1.0 |
| auto_pasc_D007252 | treat_transfer_global | 12 | 2020-08-03 | 2021-08-03 | - | 2021-08-03 | 1164 | n | absent | - | 0.7 |
| auto_pasc_D007252 | treat_transfer_global | 24 | 2019-08-03 | 2021-08-03 | - | 2021-08-03 | 696 | n | absent | - | 0.6 |
| auto_pasc_D007252 | popularity_transfer_global | 6 | 2021-02-03 | 2021-08-03 | - | 2021-08-03 | 2225 | n | absent | - | 0.2 |
| auto_pasc_D007252 | popularity_transfer_global | 12 | 2020-08-03 | 2021-08-03 | - | 2021-08-03 | 1592 | n | absent | - | 0.2 |
| auto_pasc_D007252 | popularity_transfer_global | 24 | 2019-08-03 | 2021-08-03 | - | 2021-08-03 | 1062 | n | absent | - | 0.2 |
| auto_pasc_D010455 | treat_transfer_global | 6 | 2024-09-26 | 2025-03-26 | 2025-03-26 | 2021-08-04 | 3037 | y | ranked | 17 | 9.7 |
| auto_pasc_D010455 | treat_transfer_global | 12 | 2024-03-26 | 2025-03-26 | 2025-03-26 | 2021-08-04 | 2961 | y | ranked | 30 | 7.7 |
| auto_pasc_D010455 | treat_transfer_global | 24 | 2023-03-26 | 2025-03-26 | 2025-03-26 | 2021-08-04 | 2814 | y | ranked | 72 | 5.0 |
| auto_pasc_D010455 | popularity_transfer_global | 6 | 2024-09-26 | 2025-03-26 | 2025-03-26 | 2021-08-04 | 3795 | y | ranked | 25 | 0.2 |
| auto_pasc_D010455 | popularity_transfer_global | 12 | 2024-03-26 | 2025-03-26 | 2025-03-26 | 2021-08-04 | 3694 | y | ranked | 32 | 0.2 |
| auto_pasc_D010455 | popularity_transfer_global | 24 | 2023-03-26 | 2025-03-26 | 2025-03-26 | 2021-08-04 | 3488 | y | ranked | 42 | 0.2 |
| auto_pasc_D009569 | treat_transfer_global | 6 | 2023-05-01 | 2023-11-01 | 2023-11-01 | 2021-02-01 | 2835 | y | absent | - | 5.4 |
| auto_pasc_D009569 | treat_transfer_global | 12 | 2022-11-01 | 2023-11-01 | 2023-11-01 | 2021-02-01 | 2699 | y | absent | - | 4.3 |
| auto_pasc_D009569 | treat_transfer_global | 24 | 2021-11-01 | 2023-11-01 | 2023-11-01 | 2021-02-01 | 2252 | y | absent | - | 1.5 |
| auto_pasc_D009569 | popularity_transfer_global | 6 | 2023-05-01 | 2023-11-01 | 2023-11-01 | 2021-02-01 | 3517 | y | absent | - | 0.2 |
| auto_pasc_D009569 | popularity_transfer_global | 12 | 2022-11-01 | 2023-11-01 | 2023-11-01 | 2021-02-01 | 3350 | y | absent | - | 0.1 |
| auto_pasc_D009569 | popularity_transfer_global | 24 | 2021-11-01 | 2023-11-01 | 2023-11-01 | 2021-02-01 | 2814 | y | absent | - | 0.1 |
| auto_pasc_D010750 | treat_transfer_global | 6 | 2021-03-17 | 2021-09-17 | - | 2021-09-17 | 1857 | n | absent | - | 1.2 |
| auto_pasc_D010750 | treat_transfer_global | 12 | 2020-09-17 | 2021-09-17 | - | 2021-09-17 | 1334 | n | absent | - | 0.8 |
| auto_pasc_D010750 | treat_transfer_global | 24 | 2019-09-17 | 2021-09-17 | - | 2021-09-17 | 697 | n | absent | - | 0.8 |
| auto_pasc_D010750 | popularity_transfer_global | 6 | 2021-03-17 | 2021-09-17 | - | 2021-09-17 | 2342 | n | absent | - | 0.2 |
| auto_pasc_D010750 | popularity_transfer_global | 12 | 2020-09-17 | 2021-09-17 | - | 2021-09-17 | 1768 | n | absent | - | 0.2 |
| auto_pasc_D010750 | popularity_transfer_global | 24 | 2019-09-17 | 2021-09-17 | - | 2021-09-17 | 1071 | n | absent | - | 0.1 |
| auto_pasc_D053583 | treat_transfer_global | 6 | 2020-12-28 | 2021-06-28 | - | 2021-06-28 | 1663 | n | absent | - | 0.9 |
| auto_pasc_D053583 | treat_transfer_global | 12 | 2020-06-28 | 2021-06-28 | - | 2021-06-28 | 1061 | n | absent | - | 0.8 |
| auto_pasc_D053583 | treat_transfer_global | 24 | 2019-06-28 | 2021-06-28 | - | 2021-06-28 | 695 | n | absent | - | 0.8 |
| auto_pasc_D053583 | popularity_transfer_global | 6 | 2020-12-28 | 2021-06-28 | - | 2021-06-28 | 2107 | n | absent | - | 0.2 |
| auto_pasc_D053583 | popularity_transfer_global | 12 | 2020-06-28 | 2021-06-28 | - | 2021-06-28 | 1474 | n | absent | - | 0.2 |
| auto_pasc_D053583 | popularity_transfer_global | 24 | 2019-06-28 | 2021-06-28 | - | 2021-06-28 | 1060 | n | absent | - | 0.2 |
| auto_pasc_D000071199 | treat_transfer_global | 6 | 2020-10-16 | 2021-04-16 | - | 2021-04-16 | 1436 | n | absent | - | 1.0 |
| auto_pasc_D000071199 | treat_transfer_global | 12 | 2020-04-16 | 2021-04-16 | - | 2021-04-16 | 775 | n | absent | - | 0.7 |
| auto_pasc_D000071199 | treat_transfer_global | 24 | 2019-04-16 | 2021-04-16 | - | 2021-04-16 | 693 | n | absent | - | 0.7 |
| auto_pasc_D000071199 | popularity_transfer_global | 6 | 2020-10-16 | 2021-04-16 | - | 2021-04-16 | 1867 | n | absent | - | 0.2 |
| auto_pasc_D000071199 | popularity_transfer_global | 12 | 2020-04-16 | 2021-04-16 | - | 2021-04-16 | 1159 | n | absent | - | 0.2 |
| auto_pasc_D000071199 | popularity_transfer_global | 24 | 2019-04-16 | 2021-04-16 | - | 2021-04-16 | 1055 | n | absent | - | 0.2 |
| auto_pasc_D000956 | treat_transfer_global | 6 | 2020-12-02 | 2021-06-02 | - | 2021-06-02 | 1619 | n | absent | - | 0.8 |
| auto_pasc_D000956 | treat_transfer_global | 12 | 2020-06-02 | 2021-06-02 | - | 2021-06-02 | 931 | n | absent | - | 0.7 |
| auto_pasc_D000956 | treat_transfer_global | 24 | 2019-06-02 | 2021-06-02 | - | 2021-06-02 | 695 | n | absent | - | 0.8 |
| auto_pasc_D000956 | popularity_transfer_global | 6 | 2020-12-02 | 2021-06-02 | - | 2021-06-02 | 2060 | n | absent | - | 0.2 |
| auto_pasc_D000956 | popularity_transfer_global | 12 | 2020-06-02 | 2021-06-02 | - | 2021-06-02 | 1319 | n | absent | - | 0.2 |
| auto_pasc_D000956 | popularity_transfer_global | 24 | 2019-06-02 | 2021-06-02 | - | 2021-06-02 | 1057 | n | absent | - | 0.2 |
| auto_pasc_D000086782 | treat_transfer_global | 6 | 2021-04-21 | 2021-10-21 | - | 2021-10-21 | 1918 | n | absent | - | 1.1 |
| auto_pasc_D000086782 | treat_transfer_global | 12 | 2020-10-21 | 2021-10-21 | - | 2021-10-21 | 1456 | n | absent | - | 0.8 |
| auto_pasc_D000086782 | treat_transfer_global | 24 | 2019-10-21 | 2021-10-21 | - | 2021-10-21 | 700 | n | absent | - | 0.7 |
| auto_pasc_D000086782 | popularity_transfer_global | 6 | 2021-04-21 | 2021-10-21 | - | 2021-10-21 | 2425 | n | absent | - | 0.2 |
| auto_pasc_D000086782 | popularity_transfer_global | 12 | 2020-10-21 | 2021-10-21 | - | 2021-10-21 | 1892 | n | absent | - | 0.2 |
| auto_pasc_D000086782 | popularity_transfer_global | 24 | 2019-10-21 | 2021-10-21 | - | 2021-10-21 | 1073 | n | absent | - | 0.2 |
| auto_pasc_D000935 | treat_transfer_global | 6 | 2020-07-01 | 2021-01-01 | - | 2021-01-01 | 1068 | n | absent | - | 0.8 |
| auto_pasc_D000935 | treat_transfer_global | 12 | 2020-01-01 | 2021-01-01 | - | 2021-01-01 | 705 | n | absent | - | 1.0 |
| auto_pasc_D000935 | treat_transfer_global | 24 | 2019-01-01 | 2021-01-01 | - | 2021-01-01 | 688 | n | absent | - | 0.7 |
| auto_pasc_D000935 | popularity_transfer_global | 6 | 2020-07-01 | 2021-01-01 | - | 2021-01-01 | 1486 | n | absent | - | 0.2 |
| auto_pasc_D000935 | popularity_transfer_global | 12 | 2020-01-01 | 2021-01-01 | - | 2021-01-01 | 1078 | n | absent | - | 0.2 |
| auto_pasc_D000935 | popularity_transfer_global | 24 | 2019-01-01 | 2021-01-01 | - | 2021-01-01 | 1049 | n | absent | - | 0.2 |
| auto_pasc_D000928 | treat_transfer_global | 6 | 2020-12-01 | 2021-06-01 | - | 2021-06-01 | 1616 | n | absent | - | 0.9 |
| auto_pasc_D000928 | treat_transfer_global | 12 | 2020-06-01 | 2021-06-01 | - | 2021-06-01 | 929 | n | absent | - | 0.7 |
| auto_pasc_D000928 | treat_transfer_global | 24 | 2019-06-01 | 2021-06-01 | - | 2021-06-01 | 694 | n | absent | - | 0.6 |
| auto_pasc_D000928 | popularity_transfer_global | 6 | 2020-12-01 | 2021-06-01 | - | 2021-06-01 | 2057 | n | absent | - | 0.2 |
| auto_pasc_D000928 | popularity_transfer_global | 12 | 2020-06-01 | 2021-06-01 | - | 2021-06-01 | 1317 | n | absent | - | 0.2 |
| auto_pasc_D000928 | popularity_transfer_global | 24 | 2019-06-01 | 2021-06-01 | - | 2021-06-01 | 1056 | n | absent | - | 0.2 |
| auto_pasc_D005947 | treat_transfer_global | 6 | 2022-01-17 | 2022-07-17 | 2022-07-17 | 2021-01-21 | 2358 | y | ranked | 244 | 1.8 |
| auto_pasc_D005947 | treat_transfer_global | 12 | 2021-07-17 | 2022-07-17 | 2022-07-17 | 2021-01-21 | 2107 | y | ranked | 801 | 1.1 |
| auto_pasc_D005947 | treat_transfer_global | 24 | 2020-07-17 | 2022-07-17 | 2022-07-17 | 2021-01-21 | 1103 | y | ranked | 680 | 0.7 |
| auto_pasc_D005947 | popularity_transfer_global | 6 | 2022-01-17 | 2022-07-17 | 2022-07-17 | 2021-01-21 | 2936 | y | ranked | 5 | 0.2 |
| auto_pasc_D005947 | popularity_transfer_global | 12 | 2021-07-17 | 2022-07-17 | 2022-07-17 | 2021-01-21 | 2641 | y | ranked | 11 | 0.1 |
| auto_pasc_D005947 | popularity_transfer_global | 24 | 2020-07-17 | 2022-07-17 | 2022-07-17 | 2021-01-21 | 1522 | y | ranked | 26 | 0.1 |
| auto_pasc_D006442 | treat_transfer_global | 6 | 2020-07-25 | 2021-01-25 | - | 2021-01-25 | 1124 | n | absent | - | 0.8 |
| auto_pasc_D006442 | treat_transfer_global | 12 | 2020-01-25 | 2021-01-25 | - | 2021-01-25 | 711 | n | absent | - | 0.8 |
| auto_pasc_D006442 | treat_transfer_global | 24 | 2019-01-25 | 2021-01-25 | - | 2021-01-25 | 689 | n | absent | - | 0.6 |
| auto_pasc_D006442 | popularity_transfer_global | 6 | 2020-07-25 | 2021-01-25 | - | 2021-01-25 | 1543 | n | absent | - | 0.2 |
| auto_pasc_D006442 | popularity_transfer_global | 12 | 2020-01-25 | 2021-01-25 | - | 2021-01-25 | 1085 | n | absent | - | 0.2 |
| auto_pasc_D006442 | popularity_transfer_global | 24 | 2019-01-25 | 2021-01-25 | - | 2021-01-25 | 1051 | n | absent | - | 0.2 |
| auto_pasc_D008070 | treat_transfer_global | 6 | 2025-04-28 | 2025-10-28 | 2025-10-28 | 2022-03-28 | 3085 | y | absent | - | 15.7 |
| auto_pasc_D008070 | treat_transfer_global | 12 | 2024-10-28 | 2025-10-28 | 2025-10-28 | 2022-03-28 | 3040 | y | absent | - | 13.8 |
| auto_pasc_D008070 | treat_transfer_global | 24 | 2023-10-28 | 2025-10-28 | 2025-10-28 | 2022-03-28 | 2908 | y | ranked | 82 | 9.1 |
| auto_pasc_D008070 | popularity_transfer_global | 6 | 2025-04-28 | 2025-10-28 | 2025-10-28 | 2022-03-28 | 3864 | y | absent | - | 0.3 |
| auto_pasc_D008070 | popularity_transfer_global | 12 | 2024-10-28 | 2025-10-28 | 2025-10-28 | 2022-03-28 | 3804 | y | absent | - | 0.2 |
| auto_pasc_D008070 | popularity_transfer_global | 24 | 2023-10-28 | 2025-10-28 | 2025-10-28 | 2022-03-28 | 3633 | y | ranked | 34 | 0.2 |
| auto_pasc_D001798 | treat_transfer_global | 6 | 2021-06-10 | 2021-12-10 | - | 2021-12-10 | 2027 | n | absent | - | 1.4 |
| auto_pasc_D001798 | treat_transfer_global | 12 | 2020-12-10 | 2021-12-10 | - | 2021-12-10 | 1635 | n | absent | - | 1.1 |
| auto_pasc_D001798 | treat_transfer_global | 24 | 2019-12-10 | 2021-12-10 | - | 2021-12-10 | 703 | n | absent | - | 1.0 |
| auto_pasc_D001798 | popularity_transfer_global | 6 | 2021-06-10 | 2021-12-10 | - | 2021-12-10 | 2550 | n | absent | - | 0.3 |
| auto_pasc_D001798 | popularity_transfer_global | 12 | 2020-12-10 | 2021-12-10 | - | 2021-12-10 | 2077 | n | absent | - | 0.2 |
| auto_pasc_D001798 | popularity_transfer_global | 24 | 2019-12-10 | 2021-12-10 | - | 2021-12-10 | 1077 | n | absent | - | 0.2 |
| auto_pasc_D005340 | treat_transfer_global | 6 | 2020-12-01 | 2021-06-01 | - | 2021-06-01 | 1616 | n | absent | - | 1.3 |
| auto_pasc_D005340 | treat_transfer_global | 12 | 2020-06-01 | 2021-06-01 | - | 2021-06-01 | 929 | n | absent | - | 1.3 |
| auto_pasc_D005340 | treat_transfer_global | 24 | 2019-06-01 | 2021-06-01 | - | 2021-06-01 | 694 | n | absent | - | 1.2 |
| auto_pasc_D005340 | popularity_transfer_global | 6 | 2020-12-01 | 2021-06-01 | - | 2021-06-01 | 2057 | n | absent | - | 0.3 |
| auto_pasc_D005340 | popularity_transfer_global | 12 | 2020-06-01 | 2021-06-01 | - | 2021-06-01 | 1317 | n | absent | - | 0.4 |
| auto_pasc_D005340 | popularity_transfer_global | 24 | 2019-06-01 | 2021-06-01 | - | 2021-06-01 | 1056 | n | absent | - | 0.3 |
| auto_pasc_D000090983 | treat_transfer_global | 6 | 2021-01-20 | 2021-07-20 | - | 2021-07-20 | 1715 | n | absent | - | 1.3 |
| auto_pasc_D000090983 | treat_transfer_global | 12 | 2020-07-20 | 2021-07-20 | - | 2021-07-20 | 1112 | n | absent | - | 1.4 |
| auto_pasc_D000090983 | treat_transfer_global | 24 | 2019-07-20 | 2021-07-20 | - | 2021-07-20 | 696 | n | absent | - | 1.0 |
| auto_pasc_D000090983 | popularity_transfer_global | 6 | 2021-01-20 | 2021-07-20 | - | 2021-07-20 | 2169 | n | absent | - | 0.3 |
| auto_pasc_D000090983 | popularity_transfer_global | 12 | 2020-07-20 | 2021-07-20 | - | 2021-07-20 | 1533 | n | absent | - | 0.2 |
| auto_pasc_D000090983 | popularity_transfer_global | 24 | 2019-07-20 | 2021-07-20 | - | 2021-07-20 | 1061 | n | absent | - | 0.2 |
| auto_pasc_D000090985 | treat_transfer_global | 6 | 2020-11-25 | 2021-05-25 | - | 2021-05-25 | 1596 | n | absent | - | 1.1 |
| auto_pasc_D000090985 | treat_transfer_global | 12 | 2020-05-25 | 2021-05-25 | - | 2021-05-25 | 910 | n | absent | - | 0.9 |
| auto_pasc_D000090985 | treat_transfer_global | 24 | 2019-05-25 | 2021-05-25 | - | 2021-05-25 | 694 | n | absent | - | 0.8 |
| auto_pasc_D000090985 | popularity_transfer_global | 6 | 2020-11-25 | 2021-05-25 | - | 2021-05-25 | 2038 | n | absent | - | 0.2 |
| auto_pasc_D000090985 | popularity_transfer_global | 12 | 2020-05-25 | 2021-05-25 | - | 2021-05-25 | 1295 | n | absent | - | 0.2 |
| auto_pasc_D000090985 | popularity_transfer_global | 24 | 2019-05-25 | 2021-05-25 | - | 2021-05-25 | 1056 | n | absent | - | 0.2 |
| auto_pasc_D003562 | treat_transfer_global | 6 | 2022-01-02 | 2022-07-02 | - | 2022-07-02 | 2332 | y | absent | - | 1.7 |
| auto_pasc_D003562 | treat_transfer_global | 12 | 2021-07-02 | 2022-07-02 | - | 2022-07-02 | 2087 | y | absent | - | 1.1 |
| auto_pasc_D003562 | treat_transfer_global | 24 | 2020-07-02 | 2022-07-02 | - | 2022-07-02 | 1071 | y | absent | - | 0.7 |
| auto_pasc_D003562 | popularity_transfer_global | 6 | 2022-01-02 | 2022-07-02 | - | 2022-07-02 | 2912 | y | ranked | 1282 | 0.2 |
| auto_pasc_D003562 | popularity_transfer_global | 12 | 2021-07-02 | 2022-07-02 | - | 2022-07-02 | 2616 | y | absent | - | 0.1 |
| auto_pasc_D003562 | popularity_transfer_global | 24 | 2020-07-02 | 2022-07-02 | - | 2022-07-02 | 1489 | y | absent | - | 0.1 |
| auto_pasc_D006898 | treat_transfer_global | 6 | 2022-01-02 | 2022-07-02 | - | 2022-07-02 | 2332 | y | absent | - | 0.8 |
| auto_pasc_D006898 | treat_transfer_global | 12 | 2021-07-02 | 2022-07-02 | - | 2022-07-02 | 2087 | y | absent | - | 0.8 |
| auto_pasc_D006898 | treat_transfer_global | 24 | 2020-07-02 | 2022-07-02 | - | 2022-07-02 | 1071 | y | absent | - | 0.7 |
| auto_pasc_D006898 | popularity_transfer_global | 6 | 2022-01-02 | 2022-07-02 | - | 2022-07-02 | 2912 | y | absent | - | 0.1 |
| auto_pasc_D006898 | popularity_transfer_global | 12 | 2021-07-02 | 2022-07-02 | - | 2022-07-02 | 2616 | y | absent | - | 0.1 |
| auto_pasc_D006898 | popularity_transfer_global | 24 | 2020-07-02 | 2022-07-02 | - | 2022-07-02 | 1489 | y | absent | - | 0.1 |
| auto_pasc_D008055 | treat_transfer_global | 6 | 2022-07-28 | 2023-01-30 | 2023-01-30 | 2022-01-01 | 2602 | y | ranked | 16 | 3.3 |
| auto_pasc_D008055 | treat_transfer_global | 12 | 2022-01-28 | 2023-01-30 | 2023-01-30 | 2022-01-01 | 2365 | y | ranked | 47 | 2.2 |
| auto_pasc_D008055 | treat_transfer_global | 24 | 2021-01-28 | 2023-01-30 | 2023-01-30 | 2022-01-01 | 1750 | y | ranked | 596 | 0.9 |
| auto_pasc_D008055 | popularity_transfer_global | 6 | 2022-07-28 | 2023-01-30 | 2023-01-30 | 2022-01-01 | 3241 | y | ranked | 1 | 0.2 |
| auto_pasc_D008055 | popularity_transfer_global | 12 | 2022-01-28 | 2023-01-30 | 2023-01-30 | 2022-01-01 | 2942 | y | ranked | 3 | 0.1 |
| auto_pasc_D008055 | popularity_transfer_global | 24 | 2021-01-28 | 2023-01-30 | 2023-01-30 | 2022-01-01 | 2211 | y | ranked | 13 | 0.1 |
| auto_pasc_D000577 | treat_transfer_global | 6 | 2020-08-23 | 2021-02-23 | - | 2021-02-23 | 1270 | y | absent | - | 0.7 |
| auto_pasc_D000577 | treat_transfer_global | 12 | 2020-02-23 | 2021-02-23 | - | 2021-02-23 | 717 | y | absent | - | 0.7 |
| auto_pasc_D000577 | treat_transfer_global | 24 | 2019-02-23 | 2021-02-23 | - | 2021-02-23 | 691 | y | absent | - | 1.1 |
| auto_pasc_D000577 | popularity_transfer_global | 6 | 2020-08-23 | 2021-02-23 | - | 2021-02-23 | 1700 | y | ranked | 908 | 0.2 |
| auto_pasc_D000577 | popularity_transfer_global | 12 | 2020-02-23 | 2021-02-23 | - | 2021-02-23 | 1094 | y | absent | - | 0.1 |
| auto_pasc_D000577 | popularity_transfer_global | 24 | 2019-02-23 | 2021-02-23 | - | 2021-02-23 | 1053 | y | absent | - | 0.1 |
| auto_pasc_D012313 | treat_transfer_global | 6 | 2020-08-18 | 2021-02-18 | - | 2021-02-18 | 1250 | n | absent | - | 0.9 |
| auto_pasc_D012313 | treat_transfer_global | 12 | 2020-02-18 | 2021-02-18 | - | 2021-02-18 | 717 | n | absent | - | 0.7 |
| auto_pasc_D012313 | treat_transfer_global | 24 | 2019-02-18 | 2021-02-18 | - | 2021-02-18 | 691 | n | absent | - | 0.8 |
| auto_pasc_D012313 | popularity_transfer_global | 6 | 2020-08-18 | 2021-02-18 | - | 2021-02-18 | 1677 | n | absent | - | 0.2 |
| auto_pasc_D012313 | popularity_transfer_global | 12 | 2020-02-18 | 2021-02-18 | - | 2021-02-18 | 1093 | n | absent | - | 0.2 |
| auto_pasc_D012313 | popularity_transfer_global | 24 | 2019-02-18 | 2021-02-18 | - | 2021-02-18 | 1053 | n | absent | - | 0.2 |
| auto_pasc_D016753 | treat_transfer_global | 6 | 2020-09-28 | 2021-03-31 | - | 2021-03-31 | 1369 | n | absent | - | 0.7 |
| auto_pasc_D016753 | treat_transfer_global | 12 | 2020-03-28 | 2021-03-31 | - | 2021-03-31 | 734 | n | absent | - | 0.8 |
| auto_pasc_D016753 | treat_transfer_global | 24 | 2019-03-28 | 2021-03-31 | - | 2021-03-31 | 693 | n | absent | - | 0.8 |
| auto_pasc_D016753 | popularity_transfer_global | 6 | 2020-09-28 | 2021-03-31 | - | 2021-03-31 | 1809 | n | absent | - | 0.2 |
| auto_pasc_D016753 | popularity_transfer_global | 12 | 2020-03-28 | 2021-03-31 | - | 2021-03-31 | 1114 | n | absent | - | 0.3 |
| auto_pasc_D016753 | popularity_transfer_global | 24 | 2019-03-28 | 2021-03-31 | - | 2021-03-31 | 1055 | n | absent | - | 0.2 |
| auto_pasc_D042461 | treat_transfer_global | 6 | 2020-10-13 | 2021-04-13 | - | 2021-04-13 | 1430 | n | absent | - | 1.0 |
| auto_pasc_D042461 | treat_transfer_global | 12 | 2020-04-13 | 2021-04-13 | - | 2021-04-13 | 768 | n | absent | - | 0.7 |
| auto_pasc_D042461 | treat_transfer_global | 24 | 2019-04-13 | 2021-04-13 | - | 2021-04-13 | 693 | n | absent | - | 0.7 |
| auto_pasc_D042461 | popularity_transfer_global | 6 | 2020-10-13 | 2021-04-13 | - | 2021-04-13 | 1861 | n | absent | - | 0.2 |
| auto_pasc_D042461 | popularity_transfer_global | 12 | 2020-04-13 | 2021-04-13 | - | 2021-04-13 | 1150 | n | absent | - | 0.2 |
| auto_pasc_D042461 | popularity_transfer_global | 24 | 2019-04-13 | 2021-04-13 | - | 2021-04-13 | 1055 | n | absent | - | 0.2 |
| auto_pasc_D002118 | treat_transfer_global | 6 | 2022-06-03 | 2022-12-03 | 2022-12-03 | 2022-08-09 | 2537 | y | absent | - | 2.8 |
| auto_pasc_D002118 | treat_transfer_global | 12 | 2021-12-03 | 2022-12-03 | 2022-12-03 | 2022-08-09 | 2306 | y | ranked | 606 | 2.1 |
| auto_pasc_D002118 | treat_transfer_global | 24 | 2020-12-03 | 2022-12-03 | 2022-12-03 | 2022-08-09 | 1620 | y | ranked | 861 | 1.1 |
| auto_pasc_D002118 | popularity_transfer_global | 6 | 2022-06-03 | 2022-12-03 | 2022-12-03 | 2022-08-09 | 3156 | y | absent | - | 0.2 |
| auto_pasc_D002118 | popularity_transfer_global | 12 | 2021-12-03 | 2022-12-03 | 2022-12-03 | 2022-08-09 | 2878 | y | ranked | 25 | 0.1 |
| auto_pasc_D002118 | popularity_transfer_global | 24 | 2020-12-03 | 2022-12-03 | 2022-12-03 | 2022-08-09 | 2061 | y | ranked | 49 | 0.1 |
| auto_pasc_D003165 | treat_transfer_global | 6 | 2021-08-17 | 2022-02-17 | - | 2022-02-17 | 2156 | n | absent | - | 1.7 |
| auto_pasc_D003165 | treat_transfer_global | 12 | 2021-02-17 | 2022-02-17 | - | 2022-02-17 | 1800 | n | absent | - | 1.1 |
| auto_pasc_D003165 | treat_transfer_global | 24 | 2020-02-17 | 2022-02-17 | - | 2022-02-17 | 717 | n | absent | - | 0.8 |
| auto_pasc_D003165 | popularity_transfer_global | 6 | 2021-08-17 | 2022-02-17 | - | 2022-02-17 | 2693 | n | absent | - | 0.3 |
| auto_pasc_D003165 | popularity_transfer_global | 12 | 2021-02-17 | 2022-02-17 | - | 2022-02-17 | 2259 | n | absent | - | 0.2 |
| auto_pasc_D003165 | popularity_transfer_global | 24 | 2020-02-17 | 2022-02-17 | - | 2022-02-17 | 1093 | n | absent | - | 0.2 |
| auto_pasc_D011480 | treat_transfer_global | 6 | 2020-10-02 | 2021-04-02 | - | 2021-04-02 | 1386 | n | absent | - | 0.9 |
| auto_pasc_D011480 | treat_transfer_global | 12 | 2020-04-02 | 2021-04-02 | - | 2021-04-02 | 747 | n | absent | - | 1.0 |
| auto_pasc_D011480 | treat_transfer_global | 24 | 2019-04-02 | 2021-04-02 | - | 2021-04-02 | 693 | n | absent | - | 1.0 |
| auto_pasc_D011480 | popularity_transfer_global | 6 | 2020-10-02 | 2021-04-02 | - | 2021-04-02 | 1822 | n | absent | - | 0.2 |
| auto_pasc_D011480 | popularity_transfer_global | 12 | 2020-04-02 | 2021-04-02 | - | 2021-04-02 | 1125 | n | absent | - | 0.2 |
| auto_pasc_D011480 | popularity_transfer_global | 24 | 2019-04-02 | 2021-04-02 | - | 2021-04-02 | 1055 | n | absent | - | 0.2 |
| auto_pasc_D015164 | treat_transfer_global | 6 | 2021-04-28 | 2021-10-29 | - | 2021-10-29 | 1937 | n | absent | - | 1.6 |
| auto_pasc_D015164 | treat_transfer_global | 12 | 2020-10-28 | 2021-10-29 | - | 2021-10-29 | 1489 | n | absent | - | 0.9 |
| auto_pasc_D015164 | treat_transfer_global | 24 | 2019-10-28 | 2021-10-29 | - | 2021-10-29 | 700 | n | absent | - | 0.7 |
| auto_pasc_D015164 | popularity_transfer_global | 6 | 2021-04-28 | 2021-10-29 | - | 2021-10-29 | 2446 | n | absent | - | 0.2 |
| auto_pasc_D015164 | popularity_transfer_global | 12 | 2020-10-28 | 2021-10-29 | - | 2021-10-29 | 1929 | n | absent | - | 3.9 |
| auto_pasc_D015164 | popularity_transfer_global | 24 | 2019-10-28 | 2021-10-29 | - | 2021-10-29 | 1073 | n | absent | - | 0.2 |
| auto_pasc_D016328 | treat_transfer_global | 6 | 2021-02-14 | 2021-08-14 | - | 2021-08-14 | 1795 | n | absent | - | 1.3 |
| auto_pasc_D016328 | treat_transfer_global | 12 | 2020-08-14 | 2021-08-14 | - | 2021-08-14 | 1208 | n | absent | - | 0.8 |
| auto_pasc_D016328 | treat_transfer_global | 24 | 2019-08-14 | 2021-08-14 | - | 2021-08-14 | 697 | n | absent | - | 0.9 |
| auto_pasc_D016328 | popularity_transfer_global | 6 | 2021-02-14 | 2021-08-14 | - | 2021-08-14 | 2255 | n | absent | - | 0.3 |
| auto_pasc_D016328 | popularity_transfer_global | 12 | 2020-08-14 | 2021-08-14 | - | 2021-08-14 | 1639 | n | absent | - | 0.2 |
| auto_pasc_D016328 | popularity_transfer_global | 24 | 2019-08-14 | 2021-08-14 | - | 2021-08-14 | 1064 | n | absent | - | 0.2 |
| auto_pasc_D016875 | treat_transfer_global | 6 | 2020-08-13 | 2021-02-13 | - | 2021-02-13 | 1194 | n | absent | - | 1.0 |
| auto_pasc_D016875 | treat_transfer_global | 12 | 2020-02-13 | 2021-02-13 | - | 2021-02-13 | 717 | n | absent | - | 0.7 |
| auto_pasc_D016875 | treat_transfer_global | 24 | 2019-02-13 | 2021-02-13 | - | 2021-02-13 | 690 | n | absent | - | 0.7 |
| auto_pasc_D016875 | popularity_transfer_global | 6 | 2020-08-13 | 2021-02-13 | - | 2021-02-13 | 1624 | n | absent | - | 0.2 |
| auto_pasc_D016875 | popularity_transfer_global | 12 | 2020-02-13 | 2021-02-13 | - | 2021-02-13 | 1093 | n | absent | - | 0.2 |
| auto_pasc_D016875 | popularity_transfer_global | 24 | 2019-02-13 | 2021-02-13 | - | 2021-02-13 | 1052 | n | absent | - | 0.2 |
