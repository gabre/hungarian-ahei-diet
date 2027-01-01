# Az AHEI a gyakorlatban

## A kiadvány jellege és szakmai státusza

Ez a kiadvány egy magánérdeklődésből végzett, amatőr, mesterséges intelligenciával támogatott kutató- és összefoglaló munka eredménye. Nyilvánosan hozzáférhető internetes források, tudományos publikációk, táplálkozástudományi ajánlások és élelmiszer-adatbázisok feldolgozásával készült.

Az anyag nem minősül önálló tudományos kutatásnak, szisztematikus szakirodalmi áttekintésnek, szakmai irányelvnek vagy hivatalos táplálkozástudományi ajánlásnak.

A mesterséges intelligencia a források felkutatásában, értelmezésében, összehasonlításában, a számítások elvégzésében, valamint a szöveg és a szemléltető anyagok elkészítésében is közreműködött. Ennek következtében az anyag téves következtetéseket, pontatlanságokat, számítási és hivatkozási hibákat is tartalmazhat.

A kiadvány független orvosi, dietetikusi vagy tudományos szakmai lektoráláson nem esett át.

Célja kizárólag az ismeretterjesztés, az önálló tájékozódás és a további szakmai párbeszéd elősegítése. Az olvasót arra ösztönözzük, hogy az állításokat az eredeti források alapján is ellenőrizze.

A kézikönyv egészséges felnőtteknek szól. A mennyiségek értelmezését konyhai példák segítik. Egészségügyi döntésekhez kérj személyre szabott tanácsot. [Teljes egészségügyi és felelősségi nyilatkozat](FELELOSSEG.md)

## Szabad felhasználás

A projekt saját anyagait és kódját másolhatod, átdolgozhatod és üzleti célra is használhatod. Az [önálló engedély](LICENSE.md) alapján megosztáskor elég megjelölnöd a forrást.

> Forrás – [gabre · Az AHEI a gyakorlatban](https://github.com/gabre/hungarian-ahei-diet)

Aki szabványos licencet szeretne, a saját tartalomhoz a [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.hu), a kódhoz az [MIT](LICENSE-CODE.txt) feltételeit választhatja. A külső forrásokra és betűtípusokra saját feltételeik érvényesek.

## Ötödik kiadás

A kézikönyv az étrendi mintázatoktól az AHEI-2010 pontozásán át a hétköznapi döntésekig vezet. A nyitófejezet Tessier és munkatársai kutatásából indul ki. A hPDI az egészséges növényi alapú táplálkozás mutatója. A vegetáriánus vagy vegán étrend követése önmagában nem határozza meg a pontszámot.

- **Az AHEI a gyakorlatban** · [Kézikönyv PDF-ben](kiadas/AHEI_kezikonyv.pdf) · [HTML](kiadas/AHEI_kezikonyv.html)
- **Az egészséges étrendek közös alapelvei** · [Önálló háttéranyag PDF-ben](kiadas/AHEI_kozos_alapelvek.pdf) · [HTML](kiadas/AHEI_kozos_alapelvek.html)
- [Infografikák PDF-ben](kiadas/AHEI_infografikak.pdf) · [Miért?](kiadas/AHEI_miert.png) · [Mit és hogyan?](kiadas/AHEI_mit_es_hogyan.png)

A HTML-fájlokat letöltés után böngészőben olvashatod. A nyomtatott kézikönyv 3–7. oldalán találod az egészséges étrendek közös elveit. A 9. oldal az étrendváltás kutatási eredményeit magyarázza el. A 10. oldalon az adagok és a mértékegységek, a 11. oldalon a pontozási szabályok találhatók. A 33. oldal a forrásjegyzék, a 34. oldal az egészségügyi és jogi összefoglaló. A heti önellenőrző lap saját szokásaid áttekintésére szolgál. A magyar konyhát és a mintamenüt külön füzetben dolgoztuk fel.

## Főételek és levesek – 194 főétel és 30 leves

[Harmadik, bővített kiadás (PDF, 240 oldal)](kiadas/Europai_foetelek.pdf)

Az 50 történelmi főétel mindegyikéhez rövid háttér, kattintható forrás és az AHEI szerinti módosítás leírása tartozik. A kötetben 144 regionális főétel és 30 leves is szerepel. A csirkés és pulykás változatok nem növelik a receptszámot.

## Pannon Étrend – A magyar konyha az egészséges táplálkozás alapelvei szerint

[Nyomtatható füzet](kiadas/Pannon_Etrend.pdf) · [Böngészőben olvasható változat](kiadas/Pannon_Etrend.html)

Az ötödik kiadás 93 oldalon 149 receptet tartalmaz. A só, a telített zsír és a hozzáadott cukor csökkentéséhez 86 recept hozzávalóit vagy elkészítését módosítottuk. A 17–19. oldalon az eredeti 123 recept mutatóját, a 79. oldalon 20 gyors reggelit és vacsorát, a 90. oldalon a pizzatészta és a szósz alapreceptjét és hat pizza mutatóját találod. Húsz receptnél külön változat segíti a hús vagy a felvágott helyettesítését. A HTML-változatban a hozzávalók és az alternatívák között is kereshetsz. A bevásárlólista a két felnőttre tervezett nyár végi mintahétre vonatkozik. A menü az AHEI elveit alkalmazza. A teljes pontszámot és a napi tápanyagbevitelt nem számítottuk ki. A receptek nem estek át konyhai próbán vagy független dietetikusi lektoráláson.

## Korábbi kiadások

Az [ellenőrzési jelentés](audit/AHEI_forrasellenorzes.md) a második kiadásról szól. A [harmadik kiadás](https://github.com/gabre/hungarian-ahei-diet/tree/84c59d9c0717c2930812057a03d02ca12b1793b1) tartalmazza a korábbi mintahét számításait. Az audit/check.py és az audit/eredmenyek.txt ehhez a korábbi menühöz tartozik. Az új kézikönyv önállóan használható.

A korábbi számítások megismétléséhez az ellenőrzőprogram második paramétere a harmadik kiadás HTML-fájljának helye. Python 3.10 vagy újabb, az lxml csomag és a kicsomagolt [USDA SR Legacy adatok](https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip) szükségesek.

```sh
python3 audit/check.py /path/to/csv /path/to/third-edition/AHEI_kezikonyv.html
```
