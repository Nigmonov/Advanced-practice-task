# P12: P11 loyihangizga qo'shiladigan qismlar

Bu mustaqil ilova emas. Docker qismi sinalmagan.

1. `db/`, `docs/` va `read_your_writes.py` ni hotel-booking papkasiga ko'chiring.
2. `db/init-qator.sql` qatorini `db/init.sql` ga qo'shing. Baza avval yaratilgan bo'lsa, uni psql'da bir marta bajaring.
3. `docker compose -f docker-compose.yml -f docker-compose.replica.yml up -d`
4. Ilovada: `GET /reservations/{id}` qo'shing; `choose(request.cookies)` natijasiga qarab ulanishni tanlang; har bir yozishdan keyin `cookie_after_write()` cookie'sini qo'ying.

Test: `python -m unittest -v`
