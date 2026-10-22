<!-- scripts/veri_hazirla.py tarafindan otomatik uretildi; elle duzenleme -->

### ttc3600
Etiket eslemesi: 0=ekonomi, 1=kultursanat, 2=saglik, 3=siyaset, 4=spor, 5=teknoloji

| bolum | satir | sinif dagilimi | sha256 (ilk 16) |
|---|---:|---|---|
| train | 2727 | ekonomi 468, kultursanat 404, saglik 452, siyaset 472, spor 470, teknoloji 461 | `e4d9936bf69d6c1b` |
| val | 340 | ekonomi 58, kultursanat 50, saglik 56, siyaset 59, spor 59, teknoloji 58 | `e2420d38fa2fddbb` |
| test | 340 | ekonomi 58, kultursanat 50, saglik 56, siyaset 59, spor 59, teknoloji 58 | `5859369940e61c8f` |
| val_fewshot | 340 | ekonomi 58, kultursanat 50, saglik 56, siyaset 59, spor 59, teknoloji 58 | `e2420d38fa2fddbb` |

| bolum | kar. ort | kar. medyan | kar. p95 | kar. max | kel. ort | kel. medyan | kel. p95 | kel. p99 | kel. max | >128 kel. | >256 kel. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| train | 1900.6 | 1373 | 5021 | 22742 | 247.0 | 177 | 654 | 1005 | 2939 | 64.87% | 34.03% |
| val | 1990.0 | 1485 | 5057 | 14514 | 259.0 | 193 | 654 | 1181 | 1846 | 67.65% | 37.06% |
| test | 1878.3 | 1271 | 5271 | 20048 | 244.4 | 164 | 681 | 1555 | 2690 | 63.53% | 29.12% |
| val_fewshot | 1990.0 | 1485 | 5057 | 14514 | 259.0 | 193 | 654 | 1181 | 1846 | 67.65% | 37.06% |

Sizinti (satir sayisi; tam / normalize):

- train∩val_tam: {'train_satir': 0, 'val_satir': 0}
- train∩val_normalize: {'train_satir': 0, 'val_satir': 0}
- train∩test_tam: {'train_satir': 0, 'test_satir': 0}
- train∩test_normalize: {'train_satir': 0, 'test_satir': 0}
- val∩test_tam: {'val_satir': 0, 'test_satir': 0}
- val∩test_normalize: {'val_satir': 0, 'test_satir': 0}
- train_ici_fazla_kopya_tam: 0
- train_ici_fazla_kopya_normalize: 0
- val_ici_fazla_kopya_tam: 0
- val_ici_fazla_kopya_normalize: 0
- test_ici_fazla_kopya_tam: 0
- test_ici_fazla_kopya_normalize: 0

### tsatweets
Etiket eslemesi: 0=negative, 1=notr, 2=positive

| bolum | satir | sinif dagilimi | sha256 (ilk 16) |
|---|---:|---|---|
| train | 4744 | negative 2363, notr 1145, positive 1236 | `5f5e7fc55dedad73` |
| val | 593 | negative 296, notr 143, positive 154 | `dfc3c5fbfe300695` |
| test | 593 | negative 296, notr 143, positive 154 | `222d993172396942` |
| val_fewshot | 300 | negative 100, notr 100, positive 100 | `0dd7d5f7672eaac4` |

| bolum | kar. ort | kar. medyan | kar. p95 | kar. max | kel. ort | kel. medyan | kel. p95 | kel. p99 | kel. max | >128 kel. | >256 kel. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| train | 63.9 | 59 | 126 | 145 | 9.5 | 9 | 18 | 21 | 26 | 0.00% | 0.00% |
| val | 63.8 | 59 | 129 | 142 | 9.3 | 9 | 17 | 20 | 22 | 0.00% | 0.00% |
| test | 66.1 | 62 | 127 | 140 | 9.9 | 9 | 18 | 21 | 23 | 0.00% | 0.00% |
| val_fewshot | 63.7 | 59 | 122 | 142 | 9.4 | 9 | 17 | 20 | 21 | 0.00% | 0.00% |

Sizinti (satir sayisi; tam / normalize):

- train∩val_tam: {'train_satir': 0, 'val_satir': 0}
- train∩val_normalize: {'train_satir': 0, 'val_satir': 0}
- train∩test_tam: {'train_satir': 0, 'test_satir': 0}
- train∩test_normalize: {'train_satir': 0, 'test_satir': 0}
- val∩test_tam: {'val_satir': 0, 'test_satir': 0}
- val∩test_normalize: {'val_satir': 0, 'test_satir': 0}
- train_ici_fazla_kopya_tam: 0
- train_ici_fazla_kopya_normalize: 0
- val_ici_fazla_kopya_tam: 0
- val_ici_fazla_kopya_normalize: 0
- test_ici_fazla_kopya_tam: 0
- test_ici_fazla_kopya_normalize: 0

### offenseval_tr
Etiket eslemesi: 0=NOT, 1=OFF

| bolum | satir | sinif dagilimi | sha256 (ilk 16) |
|---|---:|---|---|
| train | 28568 | NOT 23050, OFF 5518 | `1d7841b47cfbc8ad` |
| val | 3174 | NOT 2561, OFF 613 | `fb07fe807f4e2ac3` |
| test | 3528 | NOT 2812, OFF 716 | `59faacd3eedd63af` |
| val_fewshot | 200 | NOT 100, OFF 100 | `68d7977c17ef046e` |

| bolum | kar. ort | kar. medyan | kar. p95 | kar. max | kel. ort | kel. medyan | kel. p95 | kel. p99 | kel. max | >128 kel. | >256 kel. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| train | 108.4 | 85 | 268 | 401 | 15.4 | 12 | 36 | 42 | 60 | 0.00% | 0.00% |
| val | 110.1 | 86 | 272 | 550 | 15.6 | 12 | 36 | 43 | 82 | 0.00% | 0.00% |
| test | 110.7 | 89 | 271 | 366 | 15.8 | 13 | 36 | 42 | 58 | 0.00% | 0.00% |
| val_fewshot | 123.5 | 108 | 270 | 313 | 17.1 | 15 | 36 | 41 | 45 | 0.00% | 0.00% |

Sizinti (satir sayisi; tam / normalize):

- train∩val_tam: {'train_satir': 0, 'val_satir': 0}
- train∩val_normalize: {'train_satir': 0, 'val_satir': 0}
- train∩test_tam: {'train_satir': 0, 'test_satir': 0}
- train∩test_normalize: {'train_satir': 0, 'test_satir': 0}
- val∩test_tam: {'val_satir': 0, 'test_satir': 0}
- val∩test_normalize: {'val_satir': 0, 'test_satir': 0}
- train_ici_fazla_kopya_tam: 0
- train_ici_fazla_kopya_normalize: 0
- val_ici_fazla_kopya_tam: 0
- val_ici_fazla_kopya_normalize: 0
- test_ici_fazla_kopya_tam: 0
- test_ici_fazla_kopya_normalize: 0

### sst5
Etiket eslemesi (kaynak): 0=very negative, 1=negative, 2=neutral, 3=positive, 4=very positive

| bolum | satir | sinif dagilimi | sha256 (ilk 16) |
|---|---:|---|---|
| train | 8544 | negative 2218, neutral 1624, positive 2322, very negative 1092, very positive 1288 | `0e1c9a18c7e87a1b` |
| val | 1101 | negative 289, neutral 229, positive 279, very negative 139, very positive 165 | `e995d291c016f209` |
| test | 2210 | negative 633, neutral 389, positive 510, very negative 279, very positive 399 | `61c2456d6518ae68` |

| bolum | kar. ort | kar. medyan | kar. p95 | kar. max | kel. ort | kel. medyan | kel. p95 | kel. p99 | kel. max | >128 kel. | >256 kel. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| train | 102.7 | 98 | 194 | 283 | 19.1 | 18 | 35 | 43 | 52 | 0.00% | 0.00% |
| val | 103.5 | 100 | 188 | 254 | 19.3 | 19 | 35 | 42 | 49 | 0.00% | 0.00% |
| test | 102.7 | 99 | 192 | 256 | 19.2 | 18 | 35 | 42 | 56 | 0.00% | 0.00% |

Sizinti (satir sayisi; tam / normalize):

- train∩val_tam: {'train_satir': 1, 'val_satir': 2}
- train∩val_normalize: {'train_satir': 1, 'val_satir': 2}
- train∩test_tam: {'train_satir': 3, 'test_satir': 2}
- train∩test_normalize: {'train_satir': 3, 'test_satir': 2}
- val∩test_tam: {'val_satir': 0, 'test_satir': 0}
- val∩test_normalize: {'val_satir': 0, 'test_satir': 0}
- train_ici_fazla_kopya_tam: 10
- train_ici_fazla_kopya_normalize: 10
- val_ici_fazla_kopya_tam: 1
- val_ici_fazla_kopya_normalize: 1
- test_ici_fazla_kopya_tam: 0
- test_ici_fazla_kopya_normalize: 0

### sentevalcr
Etiket eslemesi (kaynak): 0=negative, 1=positive

| bolum | satir | sinif dagilimi | sha256 (ilk 16) |
|---|---:|---|---|
| train | 3012 | negative 1079, positive 1933 | `47b3ddba9de89326` |
| test | 753 | negative 286, positive 467 | `15174c424c34494e` |

| bolum | kar. ort | kar. medyan | kar. p95 | kar. max | kel. ort | kel. medyan | kel. p95 | kel. p99 | kel. max | >128 kel. | >256 kel. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| train | 95.8 | 83 | 205 | 535 | 20.0 | 18 | 42 | 59 | 106 | 0.00% | 0.00% |
| test | 98.9 | 87 | 212 | 500 | 20.7 | 19 | 43 | 61 | 99 | 0.00% | 0.00% |

Sizinti (satir sayisi; tam / normalize):

- train∩test_tam: {'train_satir': 0, 'test_satir': 0}
- train∩test_normalize: {'train_satir': 0, 'test_satir': 0}
- train_ici_fazla_kopya_tam: 0
- train_ici_fazla_kopya_normalize: 0
- test_ici_fazla_kopya_tam: 0
- test_ici_fazla_kopya_normalize: 0
