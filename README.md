# Gyakorló sablonok brácsára

Akkordmenetek gyakorlása első fekvésben kettősfogásokkal. Egyetlen, önálló HTML oldal (`index.html`), külső függőség nélkül.

## Fejezetek

- **Sablonok** – hét gyakori csárdás- és nótasablon (dúr és moll), tizenegy hangnemben.
- **Könczei-akkordkörök** – a gyakran ismétlődő akkordkörök fokjelzései, bármely hangnembe téve.
- **Legényesek** – 36 magyarlónai legényes lókottája részenként, ütemenként. A háromhúros kontrás lejegyzéseknél (Farkas János) G–D–A fogólap hármasfogásokkal.

Minden akkordhoz számolt fogás tartozik (brácsán kettősfogás, kontrán hármasfogás), a lejátszás lassú és friss csárdás, legényes és kitartott ritmusban szól, bőgővel.

## Fájlok

- `index.html` – a kész oldal.
- `src/template.html` – az oldal forrása; a `__LEG__` helyére kerülnek a legényes-adatok.
- `src/legenyesek.json` – a legényesek akkordjai strukturáltan.
- `src/legenyesek-lokotta.txt` – ugyanez kézzel olvasható átírásban.
- `build.py` – `python3 build.py` újragenerálja az `index.html`-t.

## Források

- Könczei Bálint: *A népzenei összhangzattan alapjai.* Publio, 2025. IV. fejezet: „Gyakran ismétlődő akkordkörök”.
- Árendás Péter lejegyzései: magyarlónai legényesek brácsa- és bőgőkísérete (Budapest, 1993). Az akkordjelek a füzet lókottájából átírva.
- Felvételek: ZTI Hungaricana népzenei adatbázis (zti.hungaricana.hu).
