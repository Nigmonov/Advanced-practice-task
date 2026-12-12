# ADR-006: O'qish uchun replika

**Holat:** taklif qilingan

**Muammo:** qidiruv va bron bitta PostgreSQL'da raqobatlashadi.

**Qaror:** yozishlar primary'ga, qidiruv va bron sahifasi replikaga. Mehmon yozgandan keyin 5 soniya primary'dan o'qiydi (cookie). Bron qilishdagi bandlik tekshiruvi doim primary'da. Replikatsiya asinxron.

**Oqibatlar:**
- Boshqa mehmonlar biroz eski ma'lumot ko'rishi mumkin; Redis keshi buni yana 30 soniyagacha uzaytiradi.
- Kechikish 5 soniyadan oshsa yoki cookie bo'lmasa (boshqa qurilma), mehmon bronini vaqtincha topmasligi mumkin.
- Replika to'xtasa, unga yo'naltirilgan o'qishlar xato beradi (avtomatik zaxira yo'q).
- Primary to'xtasa, bu yechim yozishni saqlab qolmaydi.
