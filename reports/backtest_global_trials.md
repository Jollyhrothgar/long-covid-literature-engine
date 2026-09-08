# Backtest 2026-09-08T20:59:07Z

methods: treat_transfer_global, popularity_transfer_global, dwpc_transfer_global; offsets in months before the anchor; anchor = disclosure

Entries whose target was already linked to A before the cutoff are counted as 'known' and excluded from the summaries.

## Summary (scored entries only)

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| dwpc_transfer_global@6m | 33 | 0.0054 | 0 | 1 | 6 | 757 |
| dwpc_transfer_global@12m | 37 | 0.0029 | 0 | 1 | 6 | 764 |
| dwpc_transfer_global@24m | 44 | 0.0025 | 0 | 1 | 4 | 574 |
| dwpc_transfer_global@36m | 46 | 0.0021 | 0 | 0 | 3 | 617 |
| popularity_transfer_global@6m | 33 | 0.0277 | 3 | 7 | 16 | 244 |
| popularity_transfer_global@12m | 37 | 0.0371 | 1 | 5 | 20 | 183 |
| popularity_transfer_global@24m | 44 | 0.0286 | 1 | 4 | 17 | 334 |
| popularity_transfer_global@36m | 46 | 0.0159 | 1 | 3 | 15 | 340 |
| treat_transfer_global@6m | 33 | 0.0049 | 0 | 2 | 8 | 550 |
| treat_transfer_global@12m | 37 | 0.0043 | 0 | 3 | 9 | 522 |
| treat_transfer_global@24m | 44 | 0.0038 | 0 | 3 | 8 | 573 |
| treat_transfer_global@36m | 46 | 0.004 | 0 | 3 | 6 | 540 |

## Summary, entries representable in the method's vocabulary only

| method@offset | n | MRR | hits@10 | hits@50 | hits@200 | median rank |
|---|---|---|---|---|---|---|
| dwpc_transfer_global@6m | 28 | 0.0064 | 0 | 1 | 6 | 622 |
| dwpc_transfer_global@12m | 32 | 0.0034 | 0 | 1 | 6 | 554 |
| dwpc_transfer_global@24m | 39 | 0.0028 | 0 | 1 | 4 | 541 |
| dwpc_transfer_global@36m | 41 | 0.0023 | 0 | 0 | 3 | 577 |
| popularity_transfer_global@6m | 28 | 0.0326 | 3 | 7 | 16 | 158 |
| popularity_transfer_global@12m | 32 | 0.0428 | 1 | 5 | 20 | 152 |
| popularity_transfer_global@24m | 39 | 0.0322 | 1 | 4 | 17 | 246 |
| popularity_transfer_global@36m | 41 | 0.0178 | 1 | 3 | 15 | 324 |
| treat_transfer_global@6m | 28 | 0.0057 | 0 | 2 | 8 | 509 |
| treat_transfer_global@12m | 32 | 0.005 | 0 | 3 | 9 | 460 |
| treat_transfer_global@24m | 39 | 0.0043 | 0 | 3 | 8 | 555 |
| treat_transfer_global@36m | 41 | 0.0045 | 0 | 3 | 6 | 503 |

## Lead time (largest offset with rank <= 50)

| tag | treat_transfer_global | popularity_transfer_global | dwpc_transfer_global |
|---|---|---|---|
| trial_pasc_D019438 | 24 | 24 | 24 |
| trial_pasc_D009271 | 36 | 36 | - |
| trial_pasc_D020123 | - | - | - |
| trial_pasc_D003078 | - | - | - |
| trial_pasc_D000547 | - | - | - |
| trial_pasc_D016666 | - | - | - |
| trial_pasc_D000077550 | 36 | - | - |
| trial_pasc_D000077483 | - | - | - |
| trial_pasc_D008687 | - | - | - |
| trial_pasc_D010889 | - | - | - |
| trial_pasc_D000068579 | - | - | - |
| trial_pasc_D015738 | - | - | - |
| trial_pasc_D000069059 | - | - | - |
| trial_pasc_D011239 | - | - | - |
| trial_pasc_D007136 | - | - | - |
| trial_pasc_D016756 | - | - | - |
| trial_pasc_D000077408 | - | - | - |
| trial_pasc_D008550 | - | - | - |
| trial_pasc_D000077592 | - | - | - |
| trial_pasc_D000078784 | - | - | - |
| trial_pasc_D003474 | - | 6 | - |
| trial_pasc_D000068877 | - | - | - |
| trial_pasc_D000069285 | - | - | - |
| trial_pasc_D011562 | - | - | - |
| trial_pasc_D008790 | - | - | - |
| trial_pasc_D024482 | - | - | - |
| trial_pasc_D002762 | - | 6 | - |
| trial_pasc_D010868 | - | - | - |
| trial_pasc_D001241 | - | 12 | - |
| trial_pasc_D019808 | - | - | - |
| trial_pasc_D009536 | - | - | - |
| trial_pasc_D000077594 | - | - | - |
| trial_pasc_D010431 | - | - | - |
| trial_pasc_D000493 | - | - | - |
| trial_pasc_D001507 | - | - | - |
| trial_pasc_D053590 | - | - | - |
| trial_pasc_D008775 | - | 36 | - |
| trial_pasc_D000069583 | 36 | 36 | - |
| trial_pasc_D000077559 | - | - | - |
| trial_pasc_D000069450 | - | - | - |
| trial_pasc_D017332 | - | - | - |
| trial_pasc_D011729 | - | - | - |
| trial_pasc_D000068698 | - | 12 | - |
| trial_pasc_D011241 | - | - | - |
| trial_pasc_D019819 | - | 24 | - |
| trial_pasc_D007649 | - | - | - |
| trial_pasc_D000068258 | - | - | - |
| trial_pasc_D000098860 | - | - | - |
| trial_pasc_D000111 | - | - | - |
| trial_pasc_D000068180 | - | - | - |

## All ranks

| tag | method | offset | cutoff | anchor | first link | disclosure | candidates | repr. | status | rank | s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| trial_pasc_D019438 | treat_transfer_global | 6 | 2022-04-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 2477 | y | ranked | 29 | 4.4 |
| trial_pasc_D019438 | treat_transfer_global | 12 | 2021-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 2234 | y | ranked | 36 | 1.1 |
| trial_pasc_D019438 | treat_transfer_global | 24 | 2020-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 1447 | y | ranked | 32 | 0.6 |
| trial_pasc_D019438 | treat_transfer_global | 36 | 2019-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 699 | y | ranked | 396 | 0.5 |
| trial_pasc_D019438 | popularity_transfer_global | 6 | 2022-04-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 3076 | y | ranked | 9 | 0.1 |
| trial_pasc_D019438 | popularity_transfer_global | 12 | 2021-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 2795 | y | ranked | 11 | 0.1 |
| trial_pasc_D019438 | popularity_transfer_global | 24 | 2020-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 1882 | y | ranked | 19 | 0.1 |
| trial_pasc_D019438 | popularity_transfer_global | 36 | 2019-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 1072 | y | ranked | 386 | 0.1 |
| trial_pasc_D019438 | dwpc_transfer_global | 6 | 2022-04-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 27516 | y | ranked | 11 | 3.1 |
| trial_pasc_D019438 | dwpc_transfer_global | 12 | 2021-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 28519 | y | ranked | 36 | 3.2 |
| trial_pasc_D019438 | dwpc_transfer_global | 24 | 2020-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 29938 | y | ranked | 41 | 3.3 |
| trial_pasc_D019438 | dwpc_transfer_global | 36 | 2019-10-19 | 2022-10-19 | 2024-09-01 | 2022-10-19 | 28014 | y | ranked | 714 | 2.9 |
| trial_pasc_D009271 | treat_transfer_global | 6 | 2020-07-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 1133 | y | ranked | 74 | 0.6 |
| trial_pasc_D009271 | treat_transfer_global | 12 | 2020-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 714 | y | ranked | 44 | 0.5 |
| trial_pasc_D009271 | treat_transfer_global | 24 | 2019-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 690 | y | ranked | 44 | 0.5 |
| trial_pasc_D009271 | treat_transfer_global | 36 | 2018-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 667 | y | ranked | 46 | 0.5 |
| trial_pasc_D009271 | popularity_transfer_global | 6 | 2020-07-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 1551 | y | ranked | 49 | 0.1 |
| trial_pasc_D009271 | popularity_transfer_global | 12 | 2020-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 1088 | y | ranked | 30 | 0.1 |
| trial_pasc_D009271 | popularity_transfer_global | 24 | 2019-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 1052 | y | ranked | 35 | 0.1 |
| trial_pasc_D009271 | popularity_transfer_global | 36 | 2018-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 1010 | y | ranked | 35 | 0.1 |
| trial_pasc_D009271 | dwpc_transfer_global | 6 | 2020-07-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 27728 | y | ranked | 281 | 3.0 |
| trial_pasc_D009271 | dwpc_transfer_global | 12 | 2020-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 28016 | y | ranked | 195 | 2.7 |
| trial_pasc_D009271 | dwpc_transfer_global | 24 | 2019-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 27420 | y | ranked | 205 | 2.8 |
| trial_pasc_D009271 | dwpc_transfer_global | 36 | 2018-01-28 | 2021-01-28 | 2024-01-01 | 2021-01-28 | 27153 | y | ranked | 205 | 2.5 |
| trial_pasc_D020123 | treat_transfer_global | 6 | 2021-01-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 1685 | y | ranked | 600 | 0.9 |
| trial_pasc_D020123 | treat_transfer_global | 12 | 2020-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 1084 | y | ranked | 460 | 0.5 |
| trial_pasc_D020123 | treat_transfer_global | 24 | 2019-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 696 | y | ranked | 555 | 0.5 |
| trial_pasc_D020123 | treat_transfer_global | 36 | 2018-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 683 | y | ranked | 540 | 0.5 |
| trial_pasc_D020123 | popularity_transfer_global | 6 | 2021-01-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 2132 | y | ranked | 182 | 0.1 |
| trial_pasc_D020123 | popularity_transfer_global | 12 | 2020-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 1504 | y | ranked | 175 | 0.1 |
| trial_pasc_D020123 | popularity_transfer_global | 24 | 2019-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 1061 | y | ranked | 334 | 0.1 |
| trial_pasc_D020123 | popularity_transfer_global | 36 | 2018-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 1041 | y | ranked | 324 | 0.1 |
| trial_pasc_D020123 | dwpc_transfer_global | 6 | 2021-01-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 27365 | y | ranked | 125 | 2.9 |
| trial_pasc_D020123 | dwpc_transfer_global | 12 | 2020-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 28252 | y | ranked | 332 | 2.9 |
| trial_pasc_D020123 | dwpc_transfer_global | 24 | 2019-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 27843 | y | ranked | 379 | 2.7 |
| trial_pasc_D020123 | dwpc_transfer_global | 36 | 2018-07-09 | 2021-07-09 | 2025-03-19 | 2021-07-09 | 27389 | y | ranked | 375 | 2.7 |
| trial_pasc_D003078 | treat_transfer_global | 6 | 2021-09-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 2188 | y | known | - | 1.5 |
| trial_pasc_D003078 | treat_transfer_global | 12 | 2021-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 1843 | y | known | - | 0.7 |
| trial_pasc_D003078 | treat_transfer_global | 24 | 2020-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 723 | y | absent | - | 0.5 |
| trial_pasc_D003078 | treat_transfer_global | 36 | 2019-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 692 | y | absent | - | 0.5 |
| trial_pasc_D003078 | popularity_transfer_global | 6 | 2021-09-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 2730 | y | known | - | 0.3 |
| trial_pasc_D003078 | popularity_transfer_global | 12 | 2021-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 2327 | y | known | - | 0.1 |
| trial_pasc_D003078 | popularity_transfer_global | 24 | 2020-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 1102 | y | absent | - | 0.1 |
| trial_pasc_D003078 | popularity_transfer_global | 36 | 2019-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 1054 | y | absent | - | 0.1 |
| trial_pasc_D003078 | dwpc_transfer_global | 6 | 2021-09-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 28507 | y | known | - | 3.2 |
| trial_pasc_D003078 | dwpc_transfer_global | 12 | 2021-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 27606 | y | known | - | 2.8 |
| trial_pasc_D003078 | dwpc_transfer_global | 24 | 2020-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 28092 | y | ranked | 305 | 2.6 |
| trial_pasc_D003078 | dwpc_transfer_global | 36 | 2019-03-10 | 2022-03-10 | 2021-04-09 | 2022-03-10 | 27353 | y | ranked | 308 | 2.5 |
| trial_pasc_D000547 | treat_transfer_global | 6 | 2022-06-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 2570 | y | known | - | 3.2 |
| trial_pasc_D000547 | treat_transfer_global | 12 | 2021-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 2334 | y | ranked | 170 | 1.3 |
| trial_pasc_D000547 | treat_transfer_global | 24 | 2020-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 1663 | y | ranked | 162 | 0.6 |
| trial_pasc_D000547 | treat_transfer_global | 36 | 2019-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 705 | y | ranked | 144 | 0.5 |
| trial_pasc_D000547 | popularity_transfer_global | 6 | 2022-06-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 3201 | y | known | - | 0.2 |
| trial_pasc_D000547 | popularity_transfer_global | 12 | 2021-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 2913 | y | ranked | 69 | 0.1 |
| trial_pasc_D000547 | popularity_transfer_global | 24 | 2020-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 2107 | y | ranked | 88 | 0.1 |
| trial_pasc_D000547 | popularity_transfer_global | 36 | 2019-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 1078 | y | ranked | 130 | 0.1 |
| trial_pasc_D000547 | dwpc_transfer_global | 6 | 2022-06-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 27175 | y | known | - | 3.2 |
| trial_pasc_D000547 | dwpc_transfer_global | 12 | 2021-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 27853 | y | ranked | 226 | 3.3 |
| trial_pasc_D000547 | dwpc_transfer_global | 24 | 2020-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 28903 | y | ranked | 132 | 2.9 |
| trial_pasc_D000547 | dwpc_transfer_global | 36 | 2019-12-26 | 2022-12-26 | 2024-01-16 | 2022-12-26 | 28647 | y | ranked | 141 | 2.7 |
| trial_pasc_D016666 | treat_transfer_global | 6 | 2022-11-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 2715 | y | known | - | 3.9 |
| trial_pasc_D016666 | treat_transfer_global | 12 | 2022-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 2515 | y | known | - | 1.9 |
| trial_pasc_D016666 | treat_transfer_global | 24 | 2021-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 1967 | y | ranked | 346 | 0.8 |
| trial_pasc_D016666 | treat_transfer_global | 36 | 2020-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 861 | y | ranked | 288 | 0.5 |
| trial_pasc_D016666 | popularity_transfer_global | 6 | 2022-11-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 3373 | y | known | - | 0.2 |
| trial_pasc_D016666 | popularity_transfer_global | 12 | 2022-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 3120 | y | known | - | 0.1 |
| trial_pasc_D016666 | popularity_transfer_global | 24 | 2021-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 2488 | y | ranked | 213 | 0.1 |
| trial_pasc_D016666 | popularity_transfer_global | 36 | 2020-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 1244 | y | ranked | 340 | 0.1 |
| trial_pasc_D016666 | dwpc_transfer_global | 6 | 2022-11-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 27828 | y | known | - | 3.2 |
| trial_pasc_D016666 | dwpc_transfer_global | 12 | 2022-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 27052 | y | known | - | 3.0 |
| trial_pasc_D016666 | dwpc_transfer_global | 24 | 2021-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 27426 | y | ranked | 278 | 3.1 |
| trial_pasc_D016666 | dwpc_transfer_global | 36 | 2020-05-15 | 2023-05-15 | 2022-09-27 | 2023-05-15 | 28709 | y | ranked | 69 | 3.4 |
| trial_pasc_D000077550 | treat_transfer_global | 6 | 2022-12-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 2747 | y | known | - | 3.5 |
| trial_pasc_D000077550 | treat_transfer_global | 12 | 2022-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 2558 | y | ranked | 161 | 2.1 |
| trial_pasc_D000077550 | treat_transfer_global | 24 | 2021-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 2030 | y | ranked | 113 | 0.7 |
| trial_pasc_D000077550 | treat_transfer_global | 36 | 2020-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 994 | y | ranked | 33 | 0.5 |
| trial_pasc_D000077550 | popularity_transfer_global | 6 | 2022-12-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 3407 | y | known | - | 0.2 |
| trial_pasc_D000077550 | popularity_transfer_global | 12 | 2022-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 3186 | y | ranked | 98 | 0.1 |
| trial_pasc_D000077550 | popularity_transfer_global | 24 | 2021-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 2553 | y | ranked | 98 | 0.1 |
| trial_pasc_D000077550 | popularity_transfer_global | 36 | 2020-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 1399 | y | ranked | 59 | 0.1 |
| trial_pasc_D000077550 | dwpc_transfer_global | 6 | 2022-12-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 27973 | y | known | - | 3.2 |
| trial_pasc_D000077550 | dwpc_transfer_global | 12 | 2022-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 27079 | y | ranked | 4860 | 3.0 |
| trial_pasc_D000077550 | dwpc_transfer_global | 24 | 2021-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 28058 | y | ranked | 5511 | 3.1 |
| trial_pasc_D000077550 | dwpc_transfer_global | 36 | 2020-06-14 | 2023-06-14 | 2024-12-10 | 2023-06-14 | 28443 | y | ranked | 2612 | 2.9 |
| trial_pasc_D000077483 | treat_transfer_global | 6 | 2023-04-15 | 2023-10-15 | - | 2023-10-15 | 2827 | y | ranked | 686 | 4.1 |
| trial_pasc_D000077483 | treat_transfer_global | 12 | 2022-10-15 | 2023-10-15 | - | 2023-10-15 | 2684 | y | ranked | 593 | 3.0 |
| trial_pasc_D000077483 | treat_transfer_global | 24 | 2021-10-15 | 2023-10-15 | - | 2023-10-15 | 2234 | y | ranked | 717 | 1.3 |
| trial_pasc_D000077483 | treat_transfer_global | 36 | 2020-10-15 | 2023-10-15 | - | 2023-10-15 | 1439 | y | ranked | 333 | 0.7 |
| trial_pasc_D000077483 | popularity_transfer_global | 6 | 2023-04-15 | 2023-10-15 | - | 2023-10-15 | 3505 | y | ranked | 384 | 0.2 |
| trial_pasc_D000077483 | popularity_transfer_global | 12 | 2022-10-15 | 2023-10-15 | - | 2023-10-15 | 3338 | y | ranked | 388 | 0.3 |
| trial_pasc_D000077483 | popularity_transfer_global | 24 | 2021-10-15 | 2023-10-15 | - | 2023-10-15 | 2795 | y | ranked | 609 | 0.1 |
| trial_pasc_D000077483 | popularity_transfer_global | 36 | 2020-10-15 | 2023-10-15 | - | 2023-10-15 | 1870 | y | ranked | 392 | 0.1 |
| trial_pasc_D000077483 | dwpc_transfer_global | 6 | 2023-04-15 | 2023-10-15 | - | 2023-10-15 | 27169 | y | ranked | 7219 | 3.5 |
| trial_pasc_D000077483 | dwpc_transfer_global | 12 | 2022-10-15 | 2023-10-15 | - | 2023-10-15 | 27792 | y | ranked | 6822 | 3.5 |
| trial_pasc_D000077483 | dwpc_transfer_global | 24 | 2021-10-15 | 2023-10-15 | - | 2023-10-15 | 28517 | y | ranked | 9096 | 3.8 |
| trial_pasc_D000077483 | dwpc_transfer_global | 36 | 2020-10-15 | 2023-10-15 | - | 2023-10-15 | 29249 | y | ranked | 6223 | 3.9 |
| trial_pasc_D008687 | treat_transfer_global | 6 | 2023-04-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 2828 | y | known | - | 5.2 |
| trial_pasc_D008687 | treat_transfer_global | 12 | 2022-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 2683 | y | known | - | 3.8 |
| trial_pasc_D008687 | treat_transfer_global | 24 | 2021-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 2234 | y | known | - | 1.3 |
| trial_pasc_D008687 | treat_transfer_global | 36 | 2020-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 1441 | y | ranked | 329 | 0.7 |
| trial_pasc_D008687 | popularity_transfer_global | 6 | 2023-04-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 3507 | y | known | - | 0.2 |
| trial_pasc_D008687 | popularity_transfer_global | 12 | 2022-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 3337 | y | known | - | 0.1 |
| trial_pasc_D008687 | popularity_transfer_global | 24 | 2021-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 2795 | y | known | - | 0.1 |
| trial_pasc_D008687 | popularity_transfer_global | 36 | 2020-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 1875 | y | ranked | 55 | 0.1 |
| trial_pasc_D008687 | dwpc_transfer_global | 6 | 2023-04-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 27314 | y | known | - | 3.9 |
| trial_pasc_D008687 | dwpc_transfer_global | 12 | 2022-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 27791 | y | known | - | 4.2 |
| trial_pasc_D008687 | dwpc_transfer_global | 24 | 2021-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 28518 | y | known | - | 4.2 |
| trial_pasc_D008687 | dwpc_transfer_global | 36 | 2020-10-18 | 2023-10-18 | 2023-05-18 | 2023-10-18 | 29295 | y | ranked | 341 | 3.9 |
| trial_pasc_D010889 | treat_transfer_global | 6 | 2020-08-01 | 2021-02-01 | - | 2021-02-01 | 1161 | y | ranked | 913 | 0.8 |
| trial_pasc_D010889 | treat_transfer_global | 12 | 2020-02-01 | 2021-02-01 | - | 2021-02-01 | 714 | y | ranked | 522 | 0.6 |
| trial_pasc_D010889 | treat_transfer_global | 24 | 2019-02-01 | 2021-02-01 | - | 2021-02-01 | 690 | y | ranked | 503 | 0.6 |
| trial_pasc_D010889 | treat_transfer_global | 36 | 2018-02-01 | 2021-02-01 | - | 2021-02-01 | 667 | y | ranked | 482 | 0.6 |
| trial_pasc_D010889 | popularity_transfer_global | 6 | 2020-08-01 | 2021-02-01 | - | 2021-02-01 | 1587 | y | ranked | 1336 | 0.1 |
| trial_pasc_D010889 | popularity_transfer_global | 12 | 2020-02-01 | 2021-02-01 | - | 2021-02-01 | 1088 | y | ranked | 927 | 0.1 |
| trial_pasc_D010889 | popularity_transfer_global | 24 | 2019-02-01 | 2021-02-01 | - | 2021-02-01 | 1052 | y | ranked | 896 | 0.1 |
| trial_pasc_D010889 | popularity_transfer_global | 36 | 2018-02-01 | 2021-02-01 | - | 2021-02-01 | 1012 | y | ranked | 861 | 0.1 |
| trial_pasc_D010889 | dwpc_transfer_global | 6 | 2020-08-01 | 2021-02-01 | - | 2021-02-01 | 27615 | y | ranked | 913 | 3.6 |
| trial_pasc_D010889 | dwpc_transfer_global | 12 | 2020-02-01 | 2021-02-01 | - | 2021-02-01 | 28024 | y | ranked | 468 | 3.3 |
| trial_pasc_D010889 | dwpc_transfer_global | 24 | 2019-02-01 | 2021-02-01 | - | 2021-02-01 | 27428 | y | ranked | 526 | 3.2 |
| trial_pasc_D010889 | dwpc_transfer_global | 36 | 2018-02-01 | 2021-02-01 | - | 2021-02-01 | 27163 | y | ranked | 589 | 3.4 |
| trial_pasc_D000068579 | treat_transfer_global | 6 | 2021-06-28 | 2021-12-29 | - | 2021-12-29 | 2061 | y | ranked | 550 | 0.8 |
| trial_pasc_D000068579 | treat_transfer_global | 12 | 2020-12-28 | 2021-12-29 | - | 2021-12-29 | 1663 | y | ranked | 613 | 0.7 |
| trial_pasc_D000068579 | treat_transfer_global | 24 | 2019-12-28 | 2021-12-29 | - | 2021-12-29 | 705 | y | ranked | 474 | 0.5 |
| trial_pasc_D000068579 | treat_transfer_global | 36 | 2018-12-28 | 2021-12-29 | - | 2021-12-29 | 688 | y | ranked | 459 | 0.5 |
| trial_pasc_D000068579 | popularity_transfer_global | 6 | 2021-06-28 | 2021-12-29 | - | 2021-12-29 | 2590 | y | ranked | 253 | 0.2 |
| trial_pasc_D000068579 | popularity_transfer_global | 12 | 2020-12-28 | 2021-12-29 | - | 2021-12-29 | 2107 | y | ranked | 277 | 0.1 |
| trial_pasc_D000068579 | popularity_transfer_global | 24 | 2019-12-28 | 2021-12-29 | - | 2021-12-29 | 1078 | y | ranked | 295 | 0.1 |
| trial_pasc_D000068579 | popularity_transfer_global | 36 | 2018-12-28 | 2021-12-29 | - | 2021-12-29 | 1049 | y | ranked | 288 | 0.1 |
| trial_pasc_D000068579 | dwpc_transfer_global | 6 | 2021-06-28 | 2021-12-29 | - | 2021-12-29 | 28046 | y | ranked | 331 | 4.1 |
| trial_pasc_D000068579 | dwpc_transfer_global | 12 | 2020-12-28 | 2021-12-29 | - | 2021-12-29 | 28906 | y | ranked | 554 | 3.7 |
| trial_pasc_D000068579 | dwpc_transfer_global | 24 | 2019-12-28 | 2021-12-29 | - | 2021-12-29 | 28649 | y | ranked | 554 | 3.6 |
| trial_pasc_D000068579 | dwpc_transfer_global | 36 | 2018-12-28 | 2021-12-29 | - | 2021-12-29 | 28096 | y | ranked | 577 | 3.3 |
| trial_pasc_D015738 | treat_transfer_global | 6 | 2021-06-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 2061 | y | ranked | 113 | 0.9 |
| trial_pasc_D015738 | treat_transfer_global | 12 | 2020-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 1663 | y | ranked | 146 | 0.8 |
| trial_pasc_D015738 | treat_transfer_global | 24 | 2019-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 705 | y | absent | - | 0.6 |
| trial_pasc_D015738 | treat_transfer_global | 36 | 2018-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 688 | y | absent | - | 0.6 |
| trial_pasc_D015738 | popularity_transfer_global | 6 | 2021-06-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 2590 | y | ranked | 70 | 0.1 |
| trial_pasc_D015738 | popularity_transfer_global | 12 | 2020-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 2107 | y | ranked | 100 | 0.1 |
| trial_pasc_D015738 | popularity_transfer_global | 24 | 2019-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 1078 | y | absent | - | 0.1 |
| trial_pasc_D015738 | popularity_transfer_global | 36 | 2018-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 1049 | y | absent | - | 0.1 |
| trial_pasc_D015738 | dwpc_transfer_global | 6 | 2021-06-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 28046 | y | ranked | 1599 | 3.9 |
| trial_pasc_D015738 | dwpc_transfer_global | 12 | 2020-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 28906 | y | ranked | 2401 | 3.9 |
| trial_pasc_D015738 | dwpc_transfer_global | 24 | 2019-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 28649 | y | ranked | 1843 | 3.5 |
| trial_pasc_D015738 | dwpc_transfer_global | 36 | 2018-12-28 | 2021-12-29 | 2023-05-31 | 2021-12-29 | 28096 | y | ranked | 1780 | 3.4 |
| trial_pasc_D000069059 | treat_transfer_global | 6 | 2021-09-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 2188 | y | ranked | 356 | 1.1 |
| trial_pasc_D000069059 | treat_transfer_global | 12 | 2021-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1843 | y | ranked | 618 | 0.8 |
| trial_pasc_D000069059 | treat_transfer_global | 24 | 2020-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 723 | y | absent | - | 0.6 |
| trial_pasc_D000069059 | treat_transfer_global | 36 | 2019-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 692 | y | absent | - | 0.6 |
| trial_pasc_D000069059 | popularity_transfer_global | 6 | 2021-09-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 2730 | y | ranked | 123 | 0.1 |
| trial_pasc_D000069059 | popularity_transfer_global | 12 | 2021-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 2327 | y | ranked | 183 | 0.1 |
| trial_pasc_D000069059 | popularity_transfer_global | 24 | 2020-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1102 | y | ranked | 342 | 0.1 |
| trial_pasc_D000069059 | popularity_transfer_global | 36 | 2019-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 1054 | y | ranked | 333 | 0.1 |
| trial_pasc_D000069059 | dwpc_transfer_global | 6 | 2021-09-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 28507 | y | ranked | 101 | 4.2 |
| trial_pasc_D000069059 | dwpc_transfer_global | 12 | 2021-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 27606 | y | ranked | 140 | 3.9 |
| trial_pasc_D000069059 | dwpc_transfer_global | 24 | 2020-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 28092 | y | ranked | 376 | 3.4 |
| trial_pasc_D000069059 | dwpc_transfer_global | 36 | 2019-03-10 | 2022-03-10 | 2025-04-14 | 2022-03-10 | 27353 | y | ranked | 403 | 3.7 |
| trial_pasc_D011239 | treat_transfer_global | 6 | 2022-05-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 2514 | y | known | - | 2.5 |
| trial_pasc_D011239 | treat_transfer_global | 12 | 2021-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 2273 | y | ranked | 258 | 1.4 |
| trial_pasc_D011239 | treat_transfer_global | 24 | 2020-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 1556 | y | ranked | 415 | 0.7 |
| trial_pasc_D011239 | treat_transfer_global | 36 | 2019-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 702 | y | ranked | 278 | 0.6 |
| trial_pasc_D011239 | popularity_transfer_global | 6 | 2022-05-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 3118 | y | known | - | 0.2 |
| trial_pasc_D011239 | popularity_transfer_global | 12 | 2021-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 2838 | y | ranked | 67 | 0.1 |
| trial_pasc_D011239 | popularity_transfer_global | 24 | 2020-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 1997 | y | ranked | 142 | 0.1 |
| trial_pasc_D011239 | popularity_transfer_global | 36 | 2019-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 1075 | y | ranked | 139 | 0.1 |
| trial_pasc_D011239 | dwpc_transfer_global | 6 | 2022-05-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 26989 | y | known | - | 4.0 |
| trial_pasc_D011239 | dwpc_transfer_global | 12 | 2021-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 27937 | y | ranked | 157 | 3.5 |
| trial_pasc_D011239 | dwpc_transfer_global | 24 | 2020-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 28957 | y | ranked | 242 | 3.2 |
| trial_pasc_D011239 | dwpc_transfer_global | 36 | 2019-11-11 | 2022-11-11 | 2024-01-06 | 2022-11-11 | 28188 | y | ranked | 357 | 3.1 |
| trial_pasc_D007136 | treat_transfer_global | 6 | 2023-01-10 | 2023-07-10 | - | 2023-07-10 | 2779 | n | absent | - | 3.9 |
| trial_pasc_D007136 | treat_transfer_global | 12 | 2022-07-10 | 2023-07-10 | - | 2023-07-10 | 2591 | n | absent | - | 2.8 |
| trial_pasc_D007136 | treat_transfer_global | 24 | 2021-07-10 | 2023-07-10 | - | 2023-07-10 | 2102 | n | absent | - | 1.0 |
| trial_pasc_D007136 | treat_transfer_global | 36 | 2020-07-10 | 2023-07-10 | - | 2023-07-10 | 1086 | n | absent | - | 0.7 |
| trial_pasc_D007136 | popularity_transfer_global | 6 | 2023-01-10 | 2023-07-10 | - | 2023-07-10 | 3442 | n | absent | - | 0.2 |
| trial_pasc_D007136 | popularity_transfer_global | 12 | 2022-07-10 | 2023-07-10 | - | 2023-07-10 | 3224 | n | absent | - | 0.2 |
| trial_pasc_D007136 | popularity_transfer_global | 24 | 2021-07-10 | 2023-07-10 | - | 2023-07-10 | 2638 | n | absent | - | 0.2 |
| trial_pasc_D007136 | popularity_transfer_global | 36 | 2020-07-10 | 2023-07-10 | - | 2023-07-10 | 1505 | n | absent | - | 0.2 |
| trial_pasc_D007136 | dwpc_transfer_global | 6 | 2023-01-10 | 2023-07-10 | - | 2023-07-10 | 26518 | n | absent | - | 3.8 |
| trial_pasc_D007136 | dwpc_transfer_global | 12 | 2022-07-10 | 2023-07-10 | - | 2023-07-10 | 27326 | n | absent | - | 3.3 |
| trial_pasc_D007136 | dwpc_transfer_global | 24 | 2021-07-10 | 2023-07-10 | - | 2023-07-10 | 27945 | n | absent | - | 3.2 |
| trial_pasc_D007136 | dwpc_transfer_global | 36 | 2020-07-10 | 2023-07-10 | - | 2023-07-10 | 28207 | n | absent | - | 3.4 |
| trial_pasc_D016756 | treat_transfer_global | 6 | 2023-09-11 | 2024-03-11 | - | 2024-03-11 | 2888 | n | absent | - | 5.9 |
| trial_pasc_D016756 | treat_transfer_global | 12 | 2023-03-11 | 2024-03-11 | - | 2024-03-11 | 2814 | n | absent | - | 4.4 |
| trial_pasc_D016756 | treat_transfer_global | 24 | 2022-03-11 | 2024-03-11 | - | 2024-03-11 | 2416 | n | absent | - | 1.7 |
| trial_pasc_D016756 | treat_transfer_global | 36 | 2021-03-11 | 2024-03-11 | - | 2024-03-11 | 1843 | n | absent | - | 0.7 |
| trial_pasc_D016756 | popularity_transfer_global | 6 | 2023-09-11 | 2024-03-11 | - | 2024-03-11 | 3599 | n | absent | - | 0.2 |
| trial_pasc_D016756 | popularity_transfer_global | 12 | 2023-03-11 | 2024-03-11 | - | 2024-03-11 | 3485 | n | absent | - | 0.2 |
| trial_pasc_D016756 | popularity_transfer_global | 24 | 2022-03-11 | 2024-03-11 | - | 2024-03-11 | 3013 | n | absent | - | 0.2 |
| trial_pasc_D016756 | popularity_transfer_global | 36 | 2021-03-11 | 2024-03-11 | - | 2024-03-11 | 2327 | n | absent | - | 0.2 |
| trial_pasc_D016756 | dwpc_transfer_global | 6 | 2023-09-11 | 2024-03-11 | - | 2024-03-11 | 28377 | n | absent | - | 3.8 |
| trial_pasc_D016756 | dwpc_transfer_global | 12 | 2023-03-11 | 2024-03-11 | - | 2024-03-11 | 27081 | n | absent | - | 3.4 |
| trial_pasc_D016756 | dwpc_transfer_global | 24 | 2022-03-11 | 2024-03-11 | - | 2024-03-11 | 27335 | n | absent | - | 3.4 |
| trial_pasc_D016756 | dwpc_transfer_global | 36 | 2021-03-11 | 2024-03-11 | - | 2024-03-11 | 27607 | n | absent | - | 3.3 |
| trial_pasc_D000077408 | treat_transfer_global | 6 | 2024-01-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 2944 | y | known | - | 6.6 |
| trial_pasc_D000077408 | treat_transfer_global | 12 | 2023-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 2871 | y | known | - | 5.3 |
| trial_pasc_D000077408 | treat_transfer_global | 24 | 2022-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 2602 | y | known | - | 2.5 |
| trial_pasc_D000077408 | treat_transfer_global | 36 | 2021-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 2123 | y | known | - | 0.9 |
| trial_pasc_D000077408 | popularity_transfer_global | 6 | 2024-01-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 3675 | y | known | - | 0.2 |
| trial_pasc_D000077408 | popularity_transfer_global | 12 | 2023-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 3574 | y | known | - | 0.1 |
| trial_pasc_D000077408 | popularity_transfer_global | 24 | 2022-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 3241 | y | known | - | 0.1 |
| trial_pasc_D000077408 | popularity_transfer_global | 36 | 2021-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 2658 | y | known | - | 0.1 |
| trial_pasc_D000077408 | dwpc_transfer_global | 6 | 2024-01-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 27200 | y | known | - | 3.5 |
| trial_pasc_D000077408 | dwpc_transfer_global | 12 | 2023-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 28141 | y | known | - | 3.4 |
| trial_pasc_D000077408 | dwpc_transfer_global | 24 | 2022-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 28171 | y | known | - | 3.6 |
| trial_pasc_D000077408 | dwpc_transfer_global | 36 | 2021-07-28 | 2024-07-31 | 2022-12-26 | 2024-07-31 | 27190 | y | known | - | 3.3 |
| trial_pasc_D008550 | treat_transfer_global | 6 | 2024-01-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 2944 | y | known | - | 6.8 |
| trial_pasc_D008550 | treat_transfer_global | 12 | 2023-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 2871 | y | known | - | 5.4 |
| trial_pasc_D008550 | treat_transfer_global | 24 | 2022-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 2602 | y | known | - | 2.5 |
| trial_pasc_D008550 | treat_transfer_global | 36 | 2021-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 2123 | y | known | - | 1.0 |
| trial_pasc_D008550 | popularity_transfer_global | 6 | 2024-01-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 3675 | y | known | - | 0.2 |
| trial_pasc_D008550 | popularity_transfer_global | 12 | 2023-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 3574 | y | known | - | 0.2 |
| trial_pasc_D008550 | popularity_transfer_global | 24 | 2022-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 3241 | y | known | - | 0.1 |
| trial_pasc_D008550 | popularity_transfer_global | 36 | 2021-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 2658 | y | known | - | 0.1 |
| trial_pasc_D008550 | dwpc_transfer_global | 6 | 2024-01-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 27200 | y | known | - | 3.6 |
| trial_pasc_D008550 | dwpc_transfer_global | 12 | 2023-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 28141 | y | known | - | 3.4 |
| trial_pasc_D008550 | dwpc_transfer_global | 24 | 2022-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 28171 | y | known | - | 3.6 |
| trial_pasc_D008550 | dwpc_transfer_global | 36 | 2021-07-28 | 2024-07-31 | 2023-01-01 | 2024-07-31 | 27190 | y | known | - | 3.3 |
| trial_pasc_D000077592 | treat_transfer_global | 6 | 2024-04-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 2961 | y | known | - | 7.0 |
| trial_pasc_D000077592 | treat_transfer_global | 12 | 2023-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 2890 | y | known | - | 6.1 |
| trial_pasc_D000077592 | treat_transfer_global | 24 | 2022-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 2679 | y | ranked | 564 | 3.0 |
| trial_pasc_D000077592 | treat_transfer_global | 36 | 2021-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 2219 | y | ranked | 503 | 1.1 |
| trial_pasc_D000077592 | popularity_transfer_global | 6 | 2024-04-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 3695 | y | known | - | 0.2 |
| trial_pasc_D000077592 | popularity_transfer_global | 12 | 2023-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 3611 | y | known | - | 0.1 |
| trial_pasc_D000077592 | popularity_transfer_global | 24 | 2022-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 3324 | y | ranked | 659 | 0.1 |
| trial_pasc_D000077592 | popularity_transfer_global | 36 | 2021-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 2776 | y | ranked | 545 | 0.1 |
| trial_pasc_D000077592 | dwpc_transfer_global | 6 | 2024-04-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 27146 | y | known | - | 3.5 |
| trial_pasc_D000077592 | dwpc_transfer_global | 12 | 2023-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 27942 | y | known | - | 3.4 |
| trial_pasc_D000077592 | dwpc_transfer_global | 24 | 2022-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 27746 | y | ranked | 158 | 3.6 |
| trial_pasc_D000077592 | dwpc_transfer_global | 36 | 2021-10-01 | 2024-10-01 | 2024-05-15 | 2024-10-01 | 28429 | y | ranked | 192 | 3.8 |
| trial_pasc_D000078784 | treat_transfer_global | 6 | 2021-03-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 1855 | y | ranked | 836 | 0.7 |
| trial_pasc_D000078784 | treat_transfer_global | 12 | 2020-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 1328 | y | absent | - | 0.6 |
| trial_pasc_D000078784 | treat_transfer_global | 24 | 2019-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 697 | y | absent | - | 0.5 |
| trial_pasc_D000078784 | treat_transfer_global | 36 | 2018-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 685 | y | absent | - | 0.5 |
| trial_pasc_D000078784 | popularity_transfer_global | 6 | 2021-03-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 2340 | y | ranked | 776 | 0.1 |
| trial_pasc_D000078784 | popularity_transfer_global | 12 | 2020-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 1759 | y | absent | - | 0.1 |
| trial_pasc_D000078784 | popularity_transfer_global | 24 | 2019-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 1071 | y | absent | - | 0.1 |
| trial_pasc_D000078784 | popularity_transfer_global | 36 | 2018-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 1044 | y | absent | - | 0.1 |
| trial_pasc_D000078784 | dwpc_transfer_global | 6 | 2021-03-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 27613 | y | ranked | 1683 | 3.4 |
| trial_pasc_D000078784 | dwpc_transfer_global | 12 | 2020-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 28873 | y | ranked | 1666 | 3.2 |
| trial_pasc_D000078784 | dwpc_transfer_global | 24 | 2019-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 27963 | y | ranked | 574 | 3.0 |
| trial_pasc_D000078784 | dwpc_transfer_global | 36 | 2018-09-16 | 2021-09-16 | 2024-02-29 | 2021-09-16 | 27801 | y | ranked | 585 | 3.0 |
| trial_pasc_D003474 | treat_transfer_global | 6 | 2021-07-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 2107 | y | ranked | 236 | 0.9 |
| trial_pasc_D003474 | treat_transfer_global | 12 | 2021-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 1714 | y | ranked | 292 | 0.9 |
| trial_pasc_D003474 | treat_transfer_global | 24 | 2020-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 710 | y | ranked | 573 | 0.6 |
| trial_pasc_D003474 | treat_transfer_global | 36 | 2019-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 689 | y | ranked | 679 | 0.5 |
| trial_pasc_D003474 | popularity_transfer_global | 6 | 2021-07-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 2641 | y | ranked | 31 | 0.1 |
| trial_pasc_D003474 | popularity_transfer_global | 12 | 2021-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 2166 | y | ranked | 66 | 0.1 |
| trial_pasc_D003474 | popularity_transfer_global | 24 | 2020-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 1084 | y | ranked | 246 | 0.1 |
| trial_pasc_D003474 | popularity_transfer_global | 36 | 2019-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 1051 | y | ranked | 336 | 0.1 |
| trial_pasc_D003474 | dwpc_transfer_global | 6 | 2021-07-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 28044 | y | ranked | 51 | 3.3 |
| trial_pasc_D003474 | dwpc_transfer_global | 12 | 2021-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 27386 | y | ranked | 88 | 3.4 |
| trial_pasc_D003474 | dwpc_transfer_global | 24 | 2020-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 28086 | y | ranked | 212 | 3.0 |
| trial_pasc_D003474 | dwpc_transfer_global | 36 | 2019-01-17 | 2022-01-17 | 2023-05-01 | 2022-01-17 | 27403 | y | ranked | 224 | 3.0 |
| trial_pasc_D000068877 | treat_transfer_global | 6 | 2021-08-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 2143 | y | ranked | 489 | 0.9 |
| trial_pasc_D000068877 | treat_transfer_global | 12 | 2021-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 1770 | y | ranked | 497 | 0.7 |
| trial_pasc_D000068877 | treat_transfer_global | 24 | 2020-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 716 | y | ranked | 565 | 0.5 |
| trial_pasc_D000068877 | treat_transfer_global | 36 | 2019-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 690 | y | ranked | 542 | 0.5 |
| trial_pasc_D000068877 | popularity_transfer_global | 6 | 2021-08-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 2681 | y | ranked | 88 | 0.1 |
| trial_pasc_D000068877 | popularity_transfer_global | 12 | 2021-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 2232 | y | ranked | 113 | 0.1 |
| trial_pasc_D000068877 | popularity_transfer_global | 24 | 2020-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 1092 | y | ranked | 227 | 0.1 |
| trial_pasc_D000068877 | popularity_transfer_global | 36 | 2019-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 1052 | y | ranked | 216 | 0.1 |
| trial_pasc_D000068877 | dwpc_transfer_global | 6 | 2021-08-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 27578 | y | ranked | 757 | 3.5 |
| trial_pasc_D000068877 | dwpc_transfer_global | 12 | 2021-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 27514 | y | ranked | 943 | 3.1 |
| trial_pasc_D000068877 | dwpc_transfer_global | 24 | 2020-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 28030 | y | ranked | 1780 | 2.9 |
| trial_pasc_D000068877 | dwpc_transfer_global | 36 | 2019-02-06 | 2022-02-06 | 2024-07-03 | 2022-02-06 | 27436 | y | ranked | 2006 | 3.1 |
| trial_pasc_D000069285 | treat_transfer_global | 6 | 2021-08-06 | 2022-02-06 | - | 2022-02-06 | 2143 | y | ranked | 521 | 0.9 |
| trial_pasc_D000069285 | treat_transfer_global | 12 | 2021-02-06 | 2022-02-06 | - | 2022-02-06 | 1770 | y | ranked | 988 | 0.7 |
| trial_pasc_D000069285 | treat_transfer_global | 24 | 2020-02-06 | 2022-02-06 | - | 2022-02-06 | 716 | y | absent | - | 0.5 |
| trial_pasc_D000069285 | treat_transfer_global | 36 | 2019-02-06 | 2022-02-06 | - | 2022-02-06 | 690 | y | absent | - | 0.5 |
| trial_pasc_D000069285 | popularity_transfer_global | 6 | 2021-08-06 | 2022-02-06 | - | 2022-02-06 | 2681 | y | ranked | 107 | 0.1 |
| trial_pasc_D000069285 | popularity_transfer_global | 12 | 2021-02-06 | 2022-02-06 | - | 2022-02-06 | 2232 | y | ranked | 192 | 0.1 |
| trial_pasc_D000069285 | popularity_transfer_global | 24 | 2020-02-06 | 2022-02-06 | - | 2022-02-06 | 1092 | y | ranked | 540 | 0.1 |
| trial_pasc_D000069285 | popularity_transfer_global | 36 | 2019-02-06 | 2022-02-06 | - | 2022-02-06 | 1052 | y | ranked | 523 | 0.1 |
| trial_pasc_D000069285 | dwpc_transfer_global | 6 | 2021-08-06 | 2022-02-06 | - | 2022-02-06 | 27578 | y | ranked | 622 | 3.3 |
| trial_pasc_D000069285 | dwpc_transfer_global | 12 | 2021-02-06 | 2022-02-06 | - | 2022-02-06 | 27514 | y | ranked | 785 | 3.0 |
| trial_pasc_D000069285 | dwpc_transfer_global | 24 | 2020-02-06 | 2022-02-06 | - | 2022-02-06 | 28030 | y | ranked | 1526 | 3.1 |
| trial_pasc_D000069285 | dwpc_transfer_global | 36 | 2019-02-06 | 2022-02-06 | - | 2022-02-06 | 27436 | y | ranked | 1585 | 2.7 |
| trial_pasc_D011562 | treat_transfer_global | 6 | 2021-09-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 2176 | y | known | - | 1.1 |
| trial_pasc_D011562 | treat_transfer_global | 12 | 2021-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 1828 | y | known | - | 0.8 |
| trial_pasc_D011562 | treat_transfer_global | 24 | 2020-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 719 | y | absent | - | 0.5 |
| trial_pasc_D011562 | treat_transfer_global | 36 | 2019-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 692 | y | absent | - | 0.5 |
| trial_pasc_D011562 | popularity_transfer_global | 6 | 2021-09-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 2717 | y | known | - | 0.1 |
| trial_pasc_D011562 | popularity_transfer_global | 12 | 2021-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 2312 | y | known | - | 0.1 |
| trial_pasc_D011562 | popularity_transfer_global | 24 | 2020-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 1096 | y | absent | - | 0.1 |
| trial_pasc_D011562 | popularity_transfer_global | 36 | 2019-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 1054 | y | absent | - | 0.1 |
| trial_pasc_D011562 | dwpc_transfer_global | 6 | 2021-09-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 28309 | y | known | - | 3.5 |
| trial_pasc_D011562 | dwpc_transfer_global | 12 | 2021-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 27655 | y | known | - | 3.5 |
| trial_pasc_D011562 | dwpc_transfer_global | 24 | 2020-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 28230 | y | ranked | 2404 | 2.9 |
| trial_pasc_D011562 | dwpc_transfer_global | 36 | 2019-03-03 | 2022-03-03 | 2024-05-28 | 2022-03-03 | 27345 | y | ranked | 3201 | 3.0 |
| trial_pasc_D008790 | treat_transfer_global | 6 | 2021-09-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 2219 | y | ranked | 314 | 1.2 |
| trial_pasc_D008790 | treat_transfer_global | 12 | 2021-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1864 | y | ranked | 266 | 0.7 |
| trial_pasc_D008790 | treat_transfer_global | 24 | 2020-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 728 | y | ranked | 101 | 0.5 |
| trial_pasc_D008790 | treat_transfer_global | 36 | 2019-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 693 | y | ranked | 99 | 0.5 |
| trial_pasc_D008790 | popularity_transfer_global | 6 | 2021-09-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 2776 | y | ranked | 144 | 0.1 |
| trial_pasc_D008790 | popularity_transfer_global | 12 | 2021-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 2350 | y | ranked | 139 | 0.1 |
| trial_pasc_D008790 | popularity_transfer_global | 24 | 2020-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1109 | y | ranked | 80 | 0.1 |
| trial_pasc_D008790 | popularity_transfer_global | 36 | 2019-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 1055 | y | ranked | 80 | 0.1 |
| trial_pasc_D008790 | dwpc_transfer_global | 6 | 2021-09-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 28578 | y | ranked | 495 | 3.5 |
| trial_pasc_D008790 | dwpc_transfer_global | 12 | 2021-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 27598 | y | ranked | 398 | 3.2 |
| trial_pasc_D008790 | dwpc_transfer_global | 24 | 2020-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 27270 | y | ranked | 240 | 3.0 |
| trial_pasc_D008790 | dwpc_transfer_global | 36 | 2019-03-23 | 2022-03-23 | 2024-05-16 | 2022-03-23 | 27315 | y | ranked | 300 | 3.0 |
| trial_pasc_D024482 | treat_transfer_global | 6 | 2021-12-01 | 2022-06-01 | - | 2022-06-01 | 2303 | y | absent | - | 1.4 |
| trial_pasc_D024482 | treat_transfer_global | 12 | 2021-06-01 | 2022-06-01 | - | 2022-06-01 | 2011 | y | absent | - | 0.8 |
| trial_pasc_D024482 | treat_transfer_global | 24 | 2020-06-01 | 2022-06-01 | - | 2022-06-01 | 929 | y | absent | - | 0.5 |
| trial_pasc_D024482 | treat_transfer_global | 36 | 2019-06-01 | 2022-06-01 | - | 2022-06-01 | 694 | y | absent | - | 0.5 |
| trial_pasc_D024482 | popularity_transfer_global | 6 | 2021-12-01 | 2022-06-01 | - | 2022-06-01 | 2873 | y | absent | - | 0.1 |
| trial_pasc_D024482 | popularity_transfer_global | 12 | 2021-06-01 | 2022-06-01 | - | 2022-06-01 | 2532 | y | absent | - | 0.1 |
| trial_pasc_D024482 | popularity_transfer_global | 24 | 2020-06-01 | 2022-06-01 | - | 2022-06-01 | 1317 | y | absent | - | 0.1 |
| trial_pasc_D024482 | popularity_transfer_global | 36 | 2019-06-01 | 2022-06-01 | - | 2022-06-01 | 1056 | y | absent | - | 0.1 |
| trial_pasc_D024482 | dwpc_transfer_global | 6 | 2021-12-01 | 2022-06-01 | - | 2022-06-01 | 27507 | y | ranked | 2894 | 3.5 |
| trial_pasc_D024482 | dwpc_transfer_global | 12 | 2021-06-01 | 2022-06-01 | - | 2022-06-01 | 27826 | y | ranked | 3504 | 3.2 |
| trial_pasc_D024482 | dwpc_transfer_global | 24 | 2020-06-01 | 2022-06-01 | - | 2022-06-01 | 27887 | y | ranked | 4040 | 3.1 |
| trial_pasc_D024482 | dwpc_transfer_global | 36 | 2019-06-01 | 2022-06-01 | - | 2022-06-01 | 27949 | y | ranked | 3754 | 3.1 |
| trial_pasc_D002762 | treat_transfer_global | 6 | 2021-12-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 2303 | y | ranked | 152 | 1.5 |
| trial_pasc_D002762 | treat_transfer_global | 12 | 2021-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 2011 | y | ranked | 185 | 0.8 |
| trial_pasc_D002762 | treat_transfer_global | 24 | 2020-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 929 | y | ranked | 281 | 0.6 |
| trial_pasc_D002762 | treat_transfer_global | 36 | 2019-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 694 | y | ranked | 330 | 0.5 |
| trial_pasc_D002762 | popularity_transfer_global | 6 | 2021-12-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 2873 | y | ranked | 39 | 0.1 |
| trial_pasc_D002762 | popularity_transfer_global | 12 | 2021-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 2532 | y | ranked | 74 | 0.1 |
| trial_pasc_D002762 | popularity_transfer_global | 24 | 2020-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1317 | y | ranked | 192 | 0.1 |
| trial_pasc_D002762 | popularity_transfer_global | 36 | 2019-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 1056 | y | ranked | 281 | 0.1 |
| trial_pasc_D002762 | dwpc_transfer_global | 6 | 2021-12-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 27507 | y | ranked | 117 | 3.9 |
| trial_pasc_D002762 | dwpc_transfer_global | 12 | 2021-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 27826 | y | ranked | 221 | 3.4 |
| trial_pasc_D002762 | dwpc_transfer_global | 24 | 2020-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 27887 | y | ranked | 522 | 3.1 |
| trial_pasc_D002762 | dwpc_transfer_global | 36 | 2019-06-01 | 2022-06-01 | 2025-01-16 | 2022-06-01 | 27949 | y | ranked | 504 | 3.5 |
| trial_pasc_D010868 | treat_transfer_global | 6 | 2022-04-01 | 2022-10-01 | - | 2022-10-01 | 2455 | y | ranked | 1636 | 2.0 |
| trial_pasc_D010868 | treat_transfer_global | 12 | 2021-10-01 | 2022-10-01 | - | 2022-10-01 | 2219 | y | ranked | 1398 | 1.2 |
| trial_pasc_D010868 | treat_transfer_global | 24 | 2020-10-01 | 2022-10-01 | - | 2022-10-01 | 1382 | y | ranked | 680 | 0.6 |
| trial_pasc_D010868 | treat_transfer_global | 36 | 2019-10-01 | 2022-10-01 | - | 2022-10-01 | 697 | y | ranked | 533 | 0.6 |
| trial_pasc_D010868 | popularity_transfer_global | 6 | 2022-04-01 | 2022-10-01 | - | 2022-10-01 | 3051 | y | ranked | 1424 | 0.1 |
| trial_pasc_D010868 | popularity_transfer_global | 12 | 2021-10-01 | 2022-10-01 | - | 2022-10-01 | 2776 | y | ranked | 1288 | 0.1 |
| trial_pasc_D010868 | popularity_transfer_global | 24 | 2020-10-01 | 2022-10-01 | - | 2022-10-01 | 1817 | y | ranked | 820 | 0.1 |
| trial_pasc_D010868 | popularity_transfer_global | 36 | 2019-10-01 | 2022-10-01 | - | 2022-10-01 | 1071 | y | ranked | 928 | 0.1 |
| trial_pasc_D010868 | dwpc_transfer_global | 6 | 2022-04-01 | 2022-10-01 | - | 2022-10-01 | 27540 | y | ranked | 981 | 3.5 |
| trial_pasc_D010868 | dwpc_transfer_global | 12 | 2021-10-01 | 2022-10-01 | - | 2022-10-01 | 28429 | y | ranked | 764 | 3.6 |
| trial_pasc_D010868 | dwpc_transfer_global | 24 | 2020-10-01 | 2022-10-01 | - | 2022-10-01 | 28925 | y | ranked | 557 | 3.6 |
| trial_pasc_D010868 | dwpc_transfer_global | 36 | 2019-10-01 | 2022-10-01 | - | 2022-10-01 | 27976 | y | ranked | 279 | 3.4 |
| trial_pasc_D001241 | treat_transfer_global | 6 | 2022-06-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 2537 | y | ranked | 62 | 3.0 |
| trial_pasc_D001241 | treat_transfer_global | 12 | 2021-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 2310 | y | ranked | 203 | 1.9 |
| trial_pasc_D001241 | treat_transfer_global | 24 | 2020-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 1631 | y | ranked | 419 | 0.9 |
| trial_pasc_D001241 | treat_transfer_global | 36 | 2019-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 703 | y | ranked | 447 | 0.7 |
| trial_pasc_D001241 | popularity_transfer_global | 6 | 2022-06-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 3156 | y | ranked | 10 | 0.2 |
| trial_pasc_D001241 | popularity_transfer_global | 12 | 2021-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 2880 | y | ranked | 15 | 0.1 |
| trial_pasc_D001241 | popularity_transfer_global | 24 | 2020-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 2072 | y | ranked | 60 | 0.1 |
| trial_pasc_D001241 | popularity_transfer_global | 36 | 2019-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 1077 | y | ranked | 170 | 0.1 |
| trial_pasc_D001241 | dwpc_transfer_global | 6 | 2022-06-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 27104 | y | ranked | 141 | 4.6 |
| trial_pasc_D001241 | dwpc_transfer_global | 12 | 2021-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 27369 | y | ranked | 140 | 3.9 |
| trial_pasc_D001241 | dwpc_transfer_global | 24 | 2020-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 29205 | y | ranked | 291 | 4.0 |
| trial_pasc_D001241 | dwpc_transfer_global | 36 | 2019-12-07 | 2022-12-07 | 2024-09-17 | 2022-12-07 | 28549 | y | ranked | 349 | 3.6 |
| trial_pasc_D019808 | treat_transfer_global | 6 | 2022-06-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 2557 | y | ranked | 253 | 2.9 |
| trial_pasc_D019808 | treat_transfer_global | 12 | 2021-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 2319 | y | ranked | 377 | 1.8 |
| trial_pasc_D019808 | treat_transfer_global | 24 | 2020-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 1638 | y | ranked | 381 | 1.0 |
| trial_pasc_D019808 | treat_transfer_global | 36 | 2019-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 703 | y | ranked | 239 | 0.7 |
| trial_pasc_D019808 | popularity_transfer_global | 6 | 2022-06-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 3185 | y | ranked | 111 | 0.2 |
| trial_pasc_D019808 | popularity_transfer_global | 12 | 2021-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 2897 | y | ranked | 145 | 1.2 |
| trial_pasc_D019808 | popularity_transfer_global | 24 | 2020-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 2078 | y | ranked | 162 | 0.1 |
| trial_pasc_D019808 | popularity_transfer_global | 36 | 2019-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 1077 | y | ranked | 182 | 0.1 |
| trial_pasc_D019808 | dwpc_transfer_global | 6 | 2022-06-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 27077 | y | ranked | 425 | 4.0 |
| trial_pasc_D019808 | dwpc_transfer_global | 12 | 2021-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 27381 | y | ranked | 400 | 3.6 |
| trial_pasc_D019808 | dwpc_transfer_global | 24 | 2020-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 29037 | y | ranked | 653 | 3.3 |
| trial_pasc_D019808 | dwpc_transfer_global | 36 | 2019-12-12 | 2022-12-12 | 2026-07-30 | 2022-12-12 | 28562 | y | ranked | 678 | 2.9 |
| trial_pasc_D009536 | treat_transfer_global | 6 | 2022-07-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 2602 | y | ranked | 509 | 2.5 |
| trial_pasc_D009536 | treat_transfer_global | 12 | 2022-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 2365 | y | ranked | 611 | 1.5 |
| trial_pasc_D009536 | treat_transfer_global | 24 | 2021-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 1750 | y | ranked | 767 | 0.7 |
| trial_pasc_D009536 | treat_transfer_global | 36 | 2020-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 714 | y | absent | - | 0.5 |
| trial_pasc_D009536 | popularity_transfer_global | 6 | 2022-07-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 3241 | y | ranked | 244 | 0.1 |
| trial_pasc_D009536 | popularity_transfer_global | 12 | 2022-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 2942 | y | ranked | 278 | 0.1 |
| trial_pasc_D009536 | popularity_transfer_global | 24 | 2021-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 2211 | y | ranked | 276 | 0.1 |
| trial_pasc_D009536 | popularity_transfer_global | 36 | 2020-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 1088 | y | ranked | 560 | 0.1 |
| trial_pasc_D009536 | dwpc_transfer_global | 6 | 2022-07-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 28171 | y | ranked | 412 | 3.2 |
| trial_pasc_D009536 | dwpc_transfer_global | 12 | 2022-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 26741 | y | ranked | 446 | 3.1 |
| trial_pasc_D009536 | dwpc_transfer_global | 24 | 2021-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 27391 | y | ranked | 394 | 3.3 |
| trial_pasc_D009536 | dwpc_transfer_global | 36 | 2020-01-28 | 2023-01-30 | 2025-05-12 | 2023-01-30 | 28016 | y | ranked | 461 | 2.8 |
| trial_pasc_D000077594 | treat_transfer_global | 6 | 2022-08-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 2606 | y | ranked | 2537 | 2.5 |
| trial_pasc_D000077594 | treat_transfer_global | 12 | 2022-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 2371 | y | ranked | 2355 | 1.5 |
| trial_pasc_D000077594 | treat_transfer_global | 24 | 2021-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 1756 | y | ranked | 1692 | 0.7 |
| trial_pasc_D000077594 | treat_transfer_global | 36 | 2020-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 714 | y | absent | - | 0.5 |
| trial_pasc_D000077594 | popularity_transfer_global | 6 | 2022-08-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 3245 | y | ranked | 568 | 0.1 |
| trial_pasc_D000077594 | popularity_transfer_global | 12 | 2022-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 2949 | y | ranked | 768 | 0.1 |
| trial_pasc_D000077594 | popularity_transfer_global | 24 | 2021-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 2219 | y | ranked | 733 | 0.1 |
| trial_pasc_D000077594 | popularity_transfer_global | 36 | 2020-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 1088 | y | absent | - | 0.1 |
| trial_pasc_D000077594 | dwpc_transfer_global | 6 | 2022-08-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 28188 | y | ranked | 2436 | 3.1 |
| trial_pasc_D000077594 | dwpc_transfer_global | 12 | 2022-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 26749 | y | ranked | 2858 | 2.9 |
| trial_pasc_D000077594 | dwpc_transfer_global | 24 | 2021-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 27680 | y | ranked | 4364 | 3.1 |
| trial_pasc_D000077594 | dwpc_transfer_global | 36 | 2020-02-01 | 2023-02-01 | 2024-01-23 | 2023-02-01 | 28024 | y | ranked | 20702 | 2.7 |
| trial_pasc_D010431 | treat_transfer_global | 6 | 2022-11-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 2733 | y | ranked | 165 | 3.2 |
| trial_pasc_D010431 | treat_transfer_global | 12 | 2022-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 2530 | y | ranked | 283 | 2.0 |
| trial_pasc_D010431 | treat_transfer_global | 24 | 2021-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1993 | y | ranked | 336 | 0.7 |
| trial_pasc_D010431 | treat_transfer_global | 36 | 2020-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 927 | y | ranked | 407 | 0.5 |
| trial_pasc_D010431 | popularity_transfer_global | 6 | 2022-11-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 3393 | y | ranked | 158 | 0.1 |
| trial_pasc_D010431 | popularity_transfer_global | 12 | 2022-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 3146 | y | ranked | 152 | 0.1 |
| trial_pasc_D010431 | popularity_transfer_global | 24 | 2021-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 2512 | y | ranked | 145 | 0.1 |
| trial_pasc_D010431 | popularity_transfer_global | 36 | 2020-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 1311 | y | ranked | 307 | 0.1 |
| trial_pasc_D010431 | dwpc_transfer_global | 6 | 2022-11-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 27884 | y | ranked | 329 | 3.1 |
| trial_pasc_D010431 | dwpc_transfer_global | 12 | 2022-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 27141 | y | ranked | 375 | 3.0 |
| trial_pasc_D010431 | dwpc_transfer_global | 24 | 2021-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 27667 | y | ranked | 460 | 2.9 |
| trial_pasc_D010431 | dwpc_transfer_global | 36 | 2020-05-28 | 2023-05-31 | 2024-10-24 | 2023-05-31 | 27804 | y | ranked | 617 | 2.8 |
| trial_pasc_D000493 | treat_transfer_global | 6 | 2023-03-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 2811 | y | ranked | 993 | 3.8 |
| trial_pasc_D000493 | treat_transfer_global | 12 | 2022-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 2642 | y | ranked | 1108 | 2.8 |
| trial_pasc_D000493 | treat_transfer_global | 24 | 2021-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 2175 | y | ranked | 1754 | 0.9 |
| trial_pasc_D000493 | treat_transfer_global | 36 | 2020-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1291 | y | ranked | 1230 | 0.5 |
| trial_pasc_D000493 | popularity_transfer_global | 6 | 2023-03-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 3483 | y | ranked | 365 | 0.1 |
| trial_pasc_D000493 | popularity_transfer_global | 12 | 2022-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 3281 | y | ranked | 402 | 0.1 |
| trial_pasc_D000493 | popularity_transfer_global | 24 | 2021-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 2715 | y | ranked | 555 | 0.1 |
| trial_pasc_D000493 | popularity_transfer_global | 36 | 2020-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 1723 | y | ranked | 531 | 0.1 |
| trial_pasc_D000493 | dwpc_transfer_global | 6 | 2023-03-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 27069 | y | ranked | 799 | 3.0 |
| trial_pasc_D000493 | dwpc_transfer_global | 12 | 2022-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 28264 | y | ranked | 753 | 3.0 |
| trial_pasc_D000493 | dwpc_transfer_global | 24 | 2021-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 28310 | y | ranked | 637 | 3.0 |
| trial_pasc_D000493 | dwpc_transfer_global | 36 | 2020-09-01 | 2023-09-01 | 2024-07-24 | 2023-09-01 | 28643 | y | ranked | 968 | 2.9 |
| trial_pasc_D001507 | treat_transfer_global | 6 | 2023-03-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 2814 | y | ranked | 2631 | 3.9 |
| trial_pasc_D001507 | treat_transfer_global | 12 | 2022-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 2645 | y | ranked | 2503 | 2.6 |
| trial_pasc_D001507 | treat_transfer_global | 24 | 2021-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 2176 | y | ranked | 2032 | 0.9 |
| trial_pasc_D001507 | treat_transfer_global | 36 | 2020-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 1305 | y | ranked | 1143 | 0.6 |
| trial_pasc_D001507 | popularity_transfer_global | 6 | 2023-03-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 3486 | y | ranked | 2206 | 0.2 |
| trial_pasc_D001507 | popularity_transfer_global | 12 | 2022-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 3285 | y | ranked | 2122 | 0.1 |
| trial_pasc_D001507 | popularity_transfer_global | 24 | 2021-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 2717 | y | ranked | 1810 | 0.1 |
| trial_pasc_D001507 | popularity_transfer_global | 36 | 2020-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 1734 | y | ranked | 1214 | 0.1 |
| trial_pasc_D001507 | dwpc_transfer_global | 6 | 2023-03-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 27025 | y | ranked | 730 | 3.2 |
| trial_pasc_D001507 | dwpc_transfer_global | 12 | 2022-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 28292 | y | ranked | 896 | 3.3 |
| trial_pasc_D001507 | dwpc_transfer_global | 24 | 2021-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 28311 | y | ranked | 1221 | 3.1 |
| trial_pasc_D001507 | dwpc_transfer_global | 36 | 2020-09-05 | 2023-09-05 | 2025-12-29 | 2023-09-05 | 28582 | y | ranked | 1954 | 2.9 |
| trial_pasc_D053590 | treat_transfer_global | 6 | 2023-03-06 | 2023-09-06 | - | 2023-09-06 | 2815 | n | absent | - | 4.0 |
| trial_pasc_D053590 | treat_transfer_global | 12 | 2022-09-06 | 2023-09-06 | - | 2023-09-06 | 2645 | n | absent | - | 2.9 |
| trial_pasc_D053590 | treat_transfer_global | 24 | 2021-09-06 | 2023-09-06 | - | 2023-09-06 | 2177 | n | absent | - | 1.0 |
| trial_pasc_D053590 | treat_transfer_global | 36 | 2020-09-06 | 2023-09-06 | - | 2023-09-06 | 1309 | n | absent | - | 0.6 |
| trial_pasc_D053590 | popularity_transfer_global | 6 | 2023-03-06 | 2023-09-06 | - | 2023-09-06 | 3486 | n | absent | - | 0.2 |
| trial_pasc_D053590 | popularity_transfer_global | 12 | 2022-09-06 | 2023-09-06 | - | 2023-09-06 | 3285 | n | absent | - | 0.2 |
| trial_pasc_D053590 | popularity_transfer_global | 24 | 2021-09-06 | 2023-09-06 | - | 2023-09-06 | 2718 | n | absent | - | 0.2 |
| trial_pasc_D053590 | popularity_transfer_global | 36 | 2020-09-06 | 2023-09-06 | - | 2023-09-06 | 1739 | n | absent | - | 0.1 |
| trial_pasc_D053590 | dwpc_transfer_global | 6 | 2023-03-06 | 2023-09-06 | - | 2023-09-06 | 27029 | n | absent | - | 3.2 |
| trial_pasc_D053590 | dwpc_transfer_global | 12 | 2022-09-06 | 2023-09-06 | - | 2023-09-06 | 28294 | n | absent | - | 3.1 |
| trial_pasc_D053590 | dwpc_transfer_global | 24 | 2021-09-06 | 2023-09-06 | - | 2023-09-06 | 28311 | n | absent | - | 3.6 |
| trial_pasc_D053590 | dwpc_transfer_global | 36 | 2020-09-06 | 2023-09-06 | - | 2023-09-06 | 28439 | n | absent | - | 2.9 |
| trial_pasc_D008775 | treat_transfer_global | 6 | 2023-04-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 2825 | y | known | - | 4.1 |
| trial_pasc_D008775 | treat_transfer_global | 12 | 2022-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 2679 | y | known | - | 2.9 |
| trial_pasc_D008775 | treat_transfer_global | 24 | 2021-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 2219 | y | known | - | 1.1 |
| trial_pasc_D008775 | treat_transfer_global | 36 | 2020-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 1382 | y | ranked | 114 | 0.6 |
| trial_pasc_D008775 | popularity_transfer_global | 6 | 2023-04-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 3502 | y | known | - | 0.2 |
| trial_pasc_D008775 | popularity_transfer_global | 12 | 2022-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 3324 | y | known | - | 0.1 |
| trial_pasc_D008775 | popularity_transfer_global | 24 | 2021-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 2776 | y | known | - | 0.1 |
| trial_pasc_D008775 | popularity_transfer_global | 36 | 2020-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 1817 | y | ranked | 26 | 0.1 |
| trial_pasc_D008775 | dwpc_transfer_global | 6 | 2023-04-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 27104 | y | known | - | 3.1 |
| trial_pasc_D008775 | dwpc_transfer_global | 12 | 2022-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 27746 | y | known | - | 3.1 |
| trial_pasc_D008775 | dwpc_transfer_global | 24 | 2021-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 28429 | y | known | - | 3.1 |
| trial_pasc_D008775 | dwpc_transfer_global | 36 | 2020-10-01 | 2023-10-01 | 2021-11-27 | 2023-10-01 | 28925 | y | ranked | 281 | 3.1 |
| trial_pasc_D000069583 | treat_transfer_global | 6 | 2023-04-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 2829 | y | ranked | 30 | 4.2 |
| trial_pasc_D000069583 | treat_transfer_global | 12 | 2022-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 2691 | y | ranked | 34 | 3.0 |
| trial_pasc_D000069583 | treat_transfer_global | 24 | 2021-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 2245 | y | ranked | 41 | 1.0 |
| trial_pasc_D000069583 | treat_transfer_global | 36 | 2020-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 1473 | y | ranked | 22 | 0.6 |
| trial_pasc_D000069583 | popularity_transfer_global | 6 | 2023-04-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 3510 | y | ranked | 2 | 0.1 |
| trial_pasc_D000069583 | popularity_transfer_global | 12 | 2022-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 3347 | y | ranked | 1 | 0.1 |
| trial_pasc_D000069583 | popularity_transfer_global | 24 | 2021-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 2808 | y | ranked | 1 | 0.1 |
| trial_pasc_D000069583 | popularity_transfer_global | 36 | 2020-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 1910 | y | ranked | 2 | 0.1 |
| trial_pasc_D000069583 | dwpc_transfer_global | 6 | 2023-04-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 27280 | y | ranked | 422 | 3.1 |
| trial_pasc_D000069583 | dwpc_transfer_global | 12 | 2022-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 27796 | y | ranked | 426 | 3.3 |
| trial_pasc_D000069583 | dwpc_transfer_global | 24 | 2021-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 28077 | y | ranked | 347 | 3.1 |
| trial_pasc_D000069583 | dwpc_transfer_global | 36 | 2020-10-24 | 2023-10-24 | 2025-02-02 | 2023-10-24 | 28794 | y | ranked | 338 | 3.1 |
| trial_pasc_D000077559 | treat_transfer_global | 6 | 2023-06-01 | 2023-12-01 | - | 2023-12-01 | 2850 | y | ranked | 2515 | 4.5 |
| trial_pasc_D000077559 | treat_transfer_global | 12 | 2022-12-01 | 2023-12-01 | - | 2023-12-01 | 2735 | y | ranked | 2369 | 3.3 |
| trial_pasc_D000077559 | treat_transfer_global | 24 | 2021-12-01 | 2023-12-01 | - | 2023-12-01 | 2303 | y | absent | - | 1.3 |
| trial_pasc_D000077559 | treat_transfer_global | 36 | 2020-12-01 | 2023-12-01 | - | 2023-12-01 | 1616 | y | absent | - | 0.7 |
| trial_pasc_D000077559 | popularity_transfer_global | 6 | 2023-06-01 | 2023-12-01 | - | 2023-12-01 | 3535 | y | ranked | 2406 | 0.7 |
| trial_pasc_D000077559 | popularity_transfer_global | 12 | 2022-12-01 | 2023-12-01 | - | 2023-12-01 | 3396 | y | ranked | 2356 | 0.2 |
| trial_pasc_D000077559 | popularity_transfer_global | 24 | 2021-12-01 | 2023-12-01 | - | 2023-12-01 | 2873 | y | absent | - | 0.1 |
| trial_pasc_D000077559 | popularity_transfer_global | 36 | 2020-12-01 | 2023-12-01 | - | 2023-12-01 | 2057 | y | absent | - | 0.1 |
| trial_pasc_D000077559 | dwpc_transfer_global | 6 | 2023-06-01 | 2023-12-01 | - | 2023-12-01 | 27667 | y | ranked | 826 | 3.3 |
| trial_pasc_D000077559 | dwpc_transfer_global | 12 | 2022-12-01 | 2023-12-01 | - | 2023-12-01 | 28011 | y | ranked | 860 | 3.3 |
| trial_pasc_D000077559 | dwpc_transfer_global | 24 | 2021-12-01 | 2023-12-01 | - | 2023-12-01 | 27507 | y | ranked | 1250 | 3.4 |
| trial_pasc_D000077559 | dwpc_transfer_global | 36 | 2020-12-01 | 2023-12-01 | - | 2023-12-01 | 29269 | y | ranked | 1547 | 3.0 |
| trial_pasc_D000069450 | treat_transfer_global | 6 | 2023-07-26 | 2024-01-26 | - | 2024-01-26 | 2870 | n | absent | - | 5.3 |
| trial_pasc_D000069450 | treat_transfer_global | 12 | 2023-01-26 | 2024-01-26 | - | 2024-01-26 | 2789 | n | absent | - | 3.9 |
| trial_pasc_D000069450 | treat_transfer_global | 24 | 2022-01-26 | 2024-01-26 | - | 2024-01-26 | 2359 | n | absent | - | 1.6 |
| trial_pasc_D000069450 | treat_transfer_global | 36 | 2021-01-26 | 2024-01-26 | - | 2024-01-26 | 1741 | n | absent | - | 0.7 |
| trial_pasc_D000069450 | popularity_transfer_global | 6 | 2023-07-26 | 2024-01-26 | - | 2024-01-26 | 3574 | n | absent | - | 0.2 |
| trial_pasc_D000069450 | popularity_transfer_global | 12 | 2023-01-26 | 2024-01-26 | - | 2024-01-26 | 3453 | n | absent | - | 0.2 |
| trial_pasc_D000069450 | popularity_transfer_global | 24 | 2022-01-26 | 2024-01-26 | - | 2024-01-26 | 2938 | n | absent | - | 0.2 |
| trial_pasc_D000069450 | popularity_transfer_global | 36 | 2021-01-26 | 2024-01-26 | - | 2024-01-26 | 2200 | n | absent | - | 0.2 |
| trial_pasc_D000069450 | dwpc_transfer_global | 6 | 2023-07-26 | 2024-01-26 | - | 2024-01-26 | 28136 | n | absent | - | 3.7 |
| trial_pasc_D000069450 | dwpc_transfer_global | 12 | 2023-01-26 | 2024-01-26 | - | 2024-01-26 | 27010 | n | absent | - | 3.3 |
| trial_pasc_D000069450 | dwpc_transfer_global | 24 | 2022-01-26 | 2024-01-26 | - | 2024-01-26 | 26970 | n | absent | - | 3.2 |
| trial_pasc_D000069450 | dwpc_transfer_global | 36 | 2021-01-26 | 2024-01-26 | - | 2024-01-26 | 27293 | n | absent | - | 3.1 |
| trial_pasc_D017332 | treat_transfer_global | 6 | 2023-09-08 | 2024-03-08 | - | 2024-03-08 | 2885 | y | ranked | 673 | 5.6 |
| trial_pasc_D017332 | treat_transfer_global | 12 | 2023-03-08 | 2024-03-08 | - | 2024-03-08 | 2815 | y | ranked | 806 | 4.1 |
| trial_pasc_D017332 | treat_transfer_global | 24 | 2022-03-08 | 2024-03-08 | - | 2024-03-08 | 2411 | y | ranked | 940 | 1.7 |
| trial_pasc_D017332 | treat_transfer_global | 36 | 2021-03-08 | 2024-03-08 | - | 2024-03-08 | 1842 | y | ranked | 987 | 0.7 |
| trial_pasc_D017332 | popularity_transfer_global | 6 | 2023-09-08 | 2024-03-08 | - | 2024-03-08 | 3597 | y | ranked | 681 | 0.2 |
| trial_pasc_D017332 | popularity_transfer_global | 12 | 2023-03-08 | 2024-03-08 | - | 2024-03-08 | 3486 | y | ranked | 830 | 0.1 |
| trial_pasc_D017332 | popularity_transfer_global | 24 | 2022-03-08 | 2024-03-08 | - | 2024-03-08 | 3005 | y | ranked | 939 | 0.1 |
| trial_pasc_D017332 | popularity_transfer_global | 36 | 2021-03-08 | 2024-03-08 | - | 2024-03-08 | 2326 | y | ranked | 1005 | 0.1 |
| trial_pasc_D017332 | dwpc_transfer_global | 6 | 2023-09-08 | 2024-03-08 | - | 2024-03-08 | 28377 | y | ranked | 1077 | 3.4 |
| trial_pasc_D017332 | dwpc_transfer_global | 12 | 2023-03-08 | 2024-03-08 | - | 2024-03-08 | 27079 | y | ranked | 790 | 3.4 |
| trial_pasc_D017332 | dwpc_transfer_global | 24 | 2022-03-08 | 2024-03-08 | - | 2024-03-08 | 27427 | y | ranked | 877 | 3.3 |
| trial_pasc_D017332 | dwpc_transfer_global | 36 | 2021-03-08 | 2024-03-08 | - | 2024-03-08 | 27604 | y | ranked | 1860 | 2.9 |
| trial_pasc_D011729 | treat_transfer_global | 6 | 2024-03-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 2955 | y | ranked | 310 | 6.6 |
| trial_pasc_D011729 | treat_transfer_global | 12 | 2023-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 2888 | y | ranked | 324 | 5.4 |
| trial_pasc_D011729 | treat_transfer_global | 24 | 2022-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 2651 | y | ranked | 316 | 2.8 |
| trial_pasc_D011729 | treat_transfer_global | 36 | 2021-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 2188 | y | ranked | 222 | 1.0 |
| trial_pasc_D011729 | popularity_transfer_global | 6 | 2024-03-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 3685 | y | ranked | 97 | 0.2 |
| trial_pasc_D011729 | popularity_transfer_global | 12 | 2023-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 3599 | y | ranked | 98 | 0.1 |
| trial_pasc_D011729 | popularity_transfer_global | 24 | 2022-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 3286 | y | ranked | 120 | 0.1 |
| trial_pasc_D011729 | popularity_transfer_global | 36 | 2021-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 2730 | y | ranked | 121 | 0.1 |
| trial_pasc_D011729 | dwpc_transfer_global | 6 | 2024-03-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 27091 | y | ranked | 3005 | 3.3 |
| trial_pasc_D011729 | dwpc_transfer_global | 12 | 2023-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 28377 | y | ranked | 3019 | 3.2 |
| trial_pasc_D011729 | dwpc_transfer_global | 24 | 2022-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 28301 | y | ranked | 2780 | 3.5 |
| trial_pasc_D011729 | dwpc_transfer_global | 36 | 2021-09-10 | 2024-09-10 | 2026-07-21 | 2024-09-10 | 28507 | y | ranked | 2123 | 3.1 |
| trial_pasc_D000068698 | treat_transfer_global | 6 | 2024-04-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 2961 | y | ranked | 150 | 6.7 |
| trial_pasc_D000068698 | treat_transfer_global | 12 | 2023-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 2890 | y | ranked | 145 | 5.6 |
| trial_pasc_D000068698 | treat_transfer_global | 24 | 2022-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 2679 | y | ranked | 251 | 3.0 |
| trial_pasc_D000068698 | treat_transfer_global | 36 | 2021-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 2219 | y | ranked | 247 | 1.2 |
| trial_pasc_D000068698 | popularity_transfer_global | 6 | 2024-04-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 3695 | y | ranked | 45 | 0.2 |
| trial_pasc_D000068698 | popularity_transfer_global | 12 | 2023-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 3611 | y | ranked | 48 | 0.1 |
| trial_pasc_D000068698 | popularity_transfer_global | 24 | 2022-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 3324 | y | ranked | 82 | 0.1 |
| trial_pasc_D000068698 | popularity_transfer_global | 36 | 2021-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 2776 | y | ranked | 116 | 0.1 |
| trial_pasc_D000068698 | dwpc_transfer_global | 6 | 2024-04-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 27146 | y | ranked | 331 | 3.4 |
| trial_pasc_D000068698 | dwpc_transfer_global | 12 | 2023-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 27942 | y | ranked | 235 | 3.3 |
| trial_pasc_D000068698 | dwpc_transfer_global | 24 | 2022-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 27746 | y | ranked | 273 | 3.3 |
| trial_pasc_D000068698 | dwpc_transfer_global | 36 | 2021-10-01 | 2024-10-01 | 2025-08-27 | 2024-10-01 | 28429 | y | ranked | 303 | 3.4 |
| trial_pasc_D011241 | treat_transfer_global | 6 | 2024-09-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 3028 | y | known | - | 8.0 |
| trial_pasc_D011241 | treat_transfer_global | 12 | 2024-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 2954 | y | known | - | 6.5 |
| trial_pasc_D011241 | treat_transfer_global | 24 | 2023-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 2811 | y | known | - | 4.1 |
| trial_pasc_D011241 | treat_transfer_global | 36 | 2022-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 2404 | y | known | - | 1.6 |
| trial_pasc_D011241 | popularity_transfer_global | 6 | 2024-09-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 3784 | y | known | - | 0.2 |
| trial_pasc_D011241 | popularity_transfer_global | 12 | 2024-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 3685 | y | known | - | 0.1 |
| trial_pasc_D011241 | popularity_transfer_global | 24 | 2023-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 3483 | y | known | - | 0.1 |
| trial_pasc_D011241 | popularity_transfer_global | 36 | 2022-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 2999 | y | known | - | 0.1 |
| trial_pasc_D011241 | dwpc_transfer_global | 6 | 2024-09-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 28053 | y | known | - | 3.5 |
| trial_pasc_D011241 | dwpc_transfer_global | 12 | 2024-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 27091 | y | known | - | 3.3 |
| trial_pasc_D011241 | dwpc_transfer_global | 24 | 2023-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 27069 | y | known | - | 3.2 |
| trial_pasc_D011241 | dwpc_transfer_global | 36 | 2022-03-01 | 2025-03-01 | 2022-11-23 | 2025-03-01 | 27296 | y | known | - | 3.2 |
| trial_pasc_D019819 | treat_transfer_global | 6 | 2024-09-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 3028 | y | known | - | 8.1 |
| trial_pasc_D019819 | treat_transfer_global | 12 | 2024-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 2954 | y | known | - | 6.9 |
| trial_pasc_D019819 | treat_transfer_global | 24 | 2023-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 2811 | y | ranked | 73 | 4.4 |
| trial_pasc_D019819 | treat_transfer_global | 36 | 2022-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 2404 | y | ranked | 284 | 1.7 |
| trial_pasc_D019819 | popularity_transfer_global | 6 | 2024-09-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 3784 | y | known | - | 0.2 |
| trial_pasc_D019819 | popularity_transfer_global | 12 | 2024-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 3685 | y | known | - | 0.1 |
| trial_pasc_D019819 | popularity_transfer_global | 24 | 2023-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 3483 | y | ranked | 49 | 0.1 |
| trial_pasc_D019819 | popularity_transfer_global | 36 | 2022-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 2999 | y | ranked | 76 | 0.1 |
| trial_pasc_D019819 | dwpc_transfer_global | 6 | 2024-09-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 28053 | y | known | - | 3.5 |
| trial_pasc_D019819 | dwpc_transfer_global | 12 | 2024-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 27091 | y | known | - | 3.3 |
| trial_pasc_D019819 | dwpc_transfer_global | 24 | 2023-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 27069 | y | ranked | 186 | 3.3 |
| trial_pasc_D019819 | dwpc_transfer_global | 36 | 2022-03-01 | 2025-03-01 | 2025-07-28 | 2025-03-01 | 27296 | y | ranked | 319 | 3.4 |
| trial_pasc_D007649 | treat_transfer_global | 6 | 2024-10-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 3040 | y | known | - | 8.9 |
| trial_pasc_D007649 | treat_transfer_global | 12 | 2024-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 2976 | y | known | - | 7.0 |
| trial_pasc_D007649 | treat_transfer_global | 24 | 2023-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 2832 | y | ranked | 180 | 4.3 |
| trial_pasc_D007649 | treat_transfer_global | 36 | 2022-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 2485 | y | ranked | 540 | 1.7 |
| trial_pasc_D007649 | popularity_transfer_global | 6 | 2024-10-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 3804 | y | known | - | 0.2 |
| trial_pasc_D007649 | popularity_transfer_global | 12 | 2024-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 3710 | y | known | - | 0.1 |
| trial_pasc_D007649 | popularity_transfer_global | 24 | 2023-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 3512 | y | ranked | 106 | 0.1 |
| trial_pasc_D007649 | popularity_transfer_global | 36 | 2022-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 3087 | y | ranked | 135 | 0.1 |
| trial_pasc_D007649 | dwpc_transfer_global | 6 | 2024-10-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 28234 | y | known | - | 3.6 |
| trial_pasc_D007649 | dwpc_transfer_global | 12 | 2024-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 27302 | y | known | - | 3.3 |
| trial_pasc_D007649 | dwpc_transfer_global | 24 | 2023-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 27398 | y | ranked | 541 | 3.4 |
| trial_pasc_D007649 | dwpc_transfer_global | 36 | 2022-04-28 | 2025-04-28 | 2025-09-15 | 2025-04-28 | 27101 | y | ranked | 481 | 3.4 |
| trial_pasc_D000068258 | treat_transfer_global | 6 | 2025-04-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 3081 | y | known | - | 9.1 |
| trial_pasc_D000068258 | treat_transfer_global | 12 | 2024-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 3040 | y | ranked | 190 | 8.3 |
| trial_pasc_D000068258 | treat_transfer_global | 24 | 2023-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 2890 | y | ranked | 340 | 5.7 |
| trial_pasc_D000068258 | treat_transfer_global | 36 | 2022-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 2679 | y | ranked | 653 | 3.0 |
| trial_pasc_D000068258 | popularity_transfer_global | 6 | 2025-04-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 3854 | y | known | - | 0.2 |
| trial_pasc_D000068258 | popularity_transfer_global | 12 | 2024-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 3798 | y | ranked | 136 | 0.1 |
| trial_pasc_D000068258 | popularity_transfer_global | 24 | 2023-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 3611 | y | ranked | 164 | 0.1 |
| trial_pasc_D000068258 | popularity_transfer_global | 36 | 2022-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 3324 | y | ranked | 185 | 0.1 |
| trial_pasc_D000068258 | dwpc_transfer_global | 6 | 2025-04-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 28297 | y | known | - | 3.6 |
| trial_pasc_D000068258 | dwpc_transfer_global | 12 | 2024-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 28536 | y | ranked | 1468 | 3.4 |
| trial_pasc_D000068258 | dwpc_transfer_global | 24 | 2023-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 27942 | y | ranked | 1465 | 3.6 |
| trial_pasc_D000068258 | dwpc_transfer_global | 36 | 2022-10-01 | 2025-10-01 | 2025-02-28 | 2025-10-01 | 27746 | y | ranked | 1840 | 3.2 |
| trial_pasc_D000098860 | treat_transfer_global | 6 | 2025-04-28 | 2025-10-30 | - | 2025-10-30 | 3085 | n | absent | - | 9.4 |
| trial_pasc_D000098860 | treat_transfer_global | 12 | 2024-10-28 | 2025-10-30 | - | 2025-10-30 | 3040 | n | absent | - | 8.5 |
| trial_pasc_D000098860 | treat_transfer_global | 24 | 2023-10-28 | 2025-10-30 | - | 2025-10-30 | 2908 | n | absent | - | 6.3 |
| trial_pasc_D000098860 | treat_transfer_global | 36 | 2022-10-28 | 2025-10-30 | - | 2025-10-30 | 2694 | n | absent | - | 3.2 |
| trial_pasc_D000098860 | popularity_transfer_global | 6 | 2025-04-28 | 2025-10-30 | - | 2025-10-30 | 3864 | n | absent | - | 0.2 |
| trial_pasc_D000098860 | popularity_transfer_global | 12 | 2024-10-28 | 2025-10-30 | - | 2025-10-30 | 3804 | n | absent | - | 0.2 |
| trial_pasc_D000098860 | popularity_transfer_global | 24 | 2023-10-28 | 2025-10-30 | - | 2025-10-30 | 3633 | n | absent | - | 0.2 |
| trial_pasc_D000098860 | popularity_transfer_global | 36 | 2022-10-28 | 2025-10-30 | - | 2025-10-30 | 3350 | n | absent | - | 0.2 |
| trial_pasc_D000098860 | dwpc_transfer_global | 6 | 2025-04-28 | 2025-10-30 | - | 2025-10-30 | 28300 | n | absent | - | 3.5 |
| trial_pasc_D000098860 | dwpc_transfer_global | 12 | 2024-10-28 | 2025-10-30 | - | 2025-10-30 | 28234 | n | absent | - | 3.6 |
| trial_pasc_D000098860 | dwpc_transfer_global | 24 | 2023-10-28 | 2025-10-30 | - | 2025-10-30 | 28107 | n | absent | - | 3.6 |
| trial_pasc_D000098860 | dwpc_transfer_global | 36 | 2022-10-28 | 2025-10-30 | - | 2025-10-30 | 27749 | n | absent | - | 3.1 |
| trial_pasc_D000111 | treat_transfer_global | 6 | 2025-11-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 3098 | y | known | - | 10.8 |
| trial_pasc_D000111 | treat_transfer_global | 12 | 2025-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 3083 | y | known | - | 9.3 |
| trial_pasc_D000111 | treat_transfer_global | 24 | 2024-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 2978 | y | known | - | 7.2 |
| trial_pasc_D000111 | treat_transfer_global | 36 | 2023-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 2839 | y | known | - | 4.5 |
| trial_pasc_D000111 | popularity_transfer_global | 6 | 2025-11-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 3878 | y | known | - | 0.2 |
| trial_pasc_D000111 | popularity_transfer_global | 12 | 2025-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 3862 | y | known | - | 0.1 |
| trial_pasc_D000111 | popularity_transfer_global | 24 | 2024-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 3715 | y | known | - | 0.1 |
| trial_pasc_D000111 | popularity_transfer_global | 36 | 2023-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 3522 | y | known | - | 0.1 |
| trial_pasc_D000111 | dwpc_transfer_global | 6 | 2025-11-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 29167 | y | known | - | 3.8 |
| trial_pasc_D000111 | dwpc_transfer_global | 12 | 2025-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 28343 | y | known | - | 3.7 |
| trial_pasc_D000111 | dwpc_transfer_global | 24 | 2024-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 27360 | y | known | - | 3.2 |
| trial_pasc_D000111 | dwpc_transfer_global | 36 | 2023-05-15 | 2026-05-15 | 2023-02-06 | 2026-05-15 | 27555 | y | known | - | 3.2 |
| trial_pasc_D000068180 | treat_transfer_global | 6 | 2026-04-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 3097 | y | known | - | 10.9 |
| trial_pasc_D000068180 | treat_transfer_global | 12 | 2025-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 3099 | y | known | - | 10.3 |
| trial_pasc_D000068180 | treat_transfer_global | 24 | 2024-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 3040 | y | ranked | 823 | 8.1 |
| trial_pasc_D000068180 | treat_transfer_global | 36 | 2023-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 2890 | y | ranked | 1014 | 5.7 |
| trial_pasc_D000068180 | popularity_transfer_global | 6 | 2026-04-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 3880 | y | known | - | 0.2 |
| trial_pasc_D000068180 | popularity_transfer_global | 12 | 2025-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 3877 | y | known | - | 0.1 |
| trial_pasc_D000068180 | popularity_transfer_global | 24 | 2024-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 3798 | y | ranked | 196 | 0.1 |
| trial_pasc_D000068180 | popularity_transfer_global | 36 | 2023-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 3611 | y | ranked | 299 | 0.1 |
| trial_pasc_D000068180 | dwpc_transfer_global | 6 | 2026-04-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 28595 | y | known | - | 4.0 |
| trial_pasc_D000068180 | dwpc_transfer_global | 12 | 2025-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 28960 | y | known | - | 3.8 |
| trial_pasc_D000068180 | dwpc_transfer_global | 24 | 2024-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 28536 | y | ranked | 1566 | 3.6 |
| trial_pasc_D000068180 | dwpc_transfer_global | 36 | 2023-10-01 | 2026-10-01 | 2025-04-08 | 2026-10-01 | 27942 | y | ranked | 1338 | 3.6 |
