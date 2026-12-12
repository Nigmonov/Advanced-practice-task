# Replika kechikishi (natijalarni o'zingiz o'lchab yozing)

Asosiy bazada: `SELECT pg_wal_lsn_diff(pg_current_wal_lsn(), replay_lsn) FROM pg_stat_replication;` (bayt)
Replikada: `SELECT now() - pg_last_xact_replay_timestamp();`
Ikkinchisi yozuv yo'q paytda ham o'sib boradi, shuning uchun tinch holatda aldaydi.

| Holat | Bayt | Vaqt |
|---|---|---|
| Tinch | | |
| Ketma-ket ko'p yozuv | | |

## Mashina to'xtaganda
- Replika to'xtatildi:
- Har bir bron replikani kutadigan qilinib (sinxron), replika to'xtatildi:
