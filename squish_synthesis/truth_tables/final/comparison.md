# Squish T-counts: ours vs Edison vs paper

Ours = best verified circuit per table (quizx `opt --full`, or pyzx full_reduce+full_optimize where it was lower).
Every set of angle circuits below passed the end-to-end physics check (decoded angles diagonalize every element).
Edison = his merged circuits (paper polynomials, select tables), rescored the same way. His SU(2) values are dropped (unverifiable).
Paper = per-group totals as printed (eig: original paper values, before Edison's ZX numbers were pasted in).

## Per-angle

| table | ours full | ours select | Edison | paper (group total) |
|---|---|---|---|---|
| Q8-th | 15 | 15 | dropped | |
| Q8-be | 7 | 7 | dropped | |
| Q8-eig | 15 | 15 | dropped | |
| **Q8 color total** | **22** | **22** | **dropped** | **28** |
| **Q8 eig** | **15** | **15** | **dropped** | **77** |
| BT-th | 37 | 20 | dropped | |
| BT-be | 15 | 26 | dropped | |
| BT-eig | 35 | 23 | dropped | |
| **BT color total** | **52** | **46** | **dropped** | **189** |
| **BT eig** | **35** | **23** | **dropped** | **84** |
| BO-th | 97 | 48 | dropped | |
| BO-be | 28 | 32 | dropped | |
| BO-eig | 66 | 44 | dropped | |
| **BO color total** | **125** | **80** | **dropped** | **917** |
| **BO eig** | **66** | **44** | **dropped** | **434** |
| D27-t1 | 23 | 23 | 38 | |
| D27-t2 | 23 | 23 | 69 | |
| D27-t3 | 31 | 31 | 30 | |
| D27-p2 | 16 | 16 | 68 | |
| D27-p4 | 31 | 31 | 180 | |
| D27-p5 | 55 | 55 | 124 | |
| D27-eig | 20 | 20 | 44 | |
| **D27 color total** | **179** | **179** | **509** | **427** |
| **D27 eig** | **20** | **20** | **44** | **28** |
| D54-t1 | 69 | 47 | 54 | |
| D54-t2 | 37 | 8 | 116 | |
| D54-t3 | 68 | 56 | 68 | |
| D54-p2 | 50 | 24 | 252 | |
| D54-p4 | 235 | 84 | 289 | |
| D54-p5 | 252 | 171 | 318 | |
| D54-eig | 106 | 65 | 200 | |
| **D54 color total** | **711** | **390** | **1097** | **2023** |
| **D54 eig** | **106** | **65** | **200** | **392** |
| S108-t1 | 315 | 122 | 364 | |
| S108-t2 | 381 | 181 | 318 | |
| S108-t3 | 225 | 115 | 350 | |
| S108-p2 | 442 | 223 | 460 | |
| S108-p4 | 588 | 363 | 510 | |
| S108-p5 | 449 | 328 | 374 | |
| S108-eig | 214 | 104 | 118 | |
| **S108 color total** | **2400** | **1332** | **2376** | **7854** |
| **S108 eig** | **214** | **104** | **118** | **469** |
| S216-t1 | 526 | 240 | 746 | |
| S216-t2 | 689 | 350 | 782 | |
| S216-t3 | 651 | 171 | 716 | |
| S216-p2 | 1047 | 591 | 1170 | |
| S216-p4 | 1200 | 674 | 1009 | |
| S216-p5 | 1131 | 649 | 880 | |
| S216-eig | 340 | 211 | 428 | |
| **S216 color total** | **5244** | **2675** | **5303** | **12789** |
| **S216 eig** | **340** | **211** | **428** | **616** |
| S648-t1 | 2716 | 1596 | 2558 | |
| S648-t2 | 2471 | 1639 | 2844 | |
| S648-t3 | 2573 | 1691 | 2544 | |
| S648-p2 | 3208 | 1755 | 3412 | |
| S648-p4 | 3070 | 1954 | 3064 | |
| S648-p5 | 3065 | 1596 | 3222 | |
| S648-eig | 2252 | 1602 | 2874 | |
| **S648 color total** | **17103** | **10231** | **17644** | **89194** |
| **S648 eig** | **2252** | **1602** | **2874** | **13615** |

## Summary (color squish total / eig squish)

| group | ours full | ours select | Edison | paper | select vs paper |
|---|---|---|---|---|---|
| Q8 | 22 / 15 | 22 / 15 | dropped | 28 / 77 | 1.3x / 5.1x |
| BT | 52 / 35 | 46 / 23 | dropped | 189 / 84 | 4.1x / 3.7x |
| BO | 125 / 66 | 80 / 44 | dropped | 917 / 434 | 11.5x / 9.9x |
| D27 | 179 / 20 | 179 / 20 | 509 / 44 | 427 / 28 | 2.4x / 1.4x |
| D54 | 711 / 106 | 390 / 65 | 1097 / 200 | 2023 / 392 | 5.2x / 6.0x |
| S108 | 2400 / 214 | 1332 / 104 | 2376 / 118 | 7854 / 469 | 5.9x / 4.5x |
| S216 | 5244 / 340 | 2675 / 211 | 5303 / 428 | 12789 / 616 | 4.8x / 2.9x |
| S648 | 17103 / 2252 | 10231 / 1602 | 17644 / 2874 | 89194 / 13615 | 8.7x / 8.5x |
