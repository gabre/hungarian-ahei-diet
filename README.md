# Az AHEI a gyakorlatban

AHEI étrend és magyar változat kutatási eredményei

**Ismeretterjesztő anyag egészséges felnőtteknek. Független dietetikus még nem lektorálta.** A receptek és a számítások példák. Egészségügyi döntésekhez kérj személyre szabott tanácsot. [Teljes egészségügyi és felelősségi nyilatkozat](FELELOSSEG.md)

## Szabad felhasználás

A projekt saját anyagait és kódját másolhatod, átdolgozhatod és üzleti célra is használhatod. Az [önálló engedély](LICENSE.md) alapján megosztáskor elég megjelölnöd a forrást.

> Forrás – [gabre · Az AHEI a gyakorlatban](https://github.com/gabre/hungarian-ahei-diet)

Aki szabványos licencet szeretne, a saját tartalomhoz a [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.hu), a kódhoz az [MIT](LICENSE-CODE.txt) feltételeit választhatja. A külső forrásokra és betűtípusokra saját feltételeik érvényesek.

## Harmadik kiadás

A 2026. december 28-i forrásellenőrzés a második kiadásra vonatkozik. A javítások már szerepelnek a harmadik kiadásban. A 38–40. oldal tartalmazza a tápanyageredményeket, a fitát- és D-vitamin-számítást és a zöldségadagok levezetését. A receptek és a bevásárlólista változatlanok.

- [Kritikai jelentés](audit/AHEI_forrasellenorzes.md)
- [Webes kézikönyv](kiadas/AHEI_kezikonyv.html) · letöltés után böngészőben nyitható meg
- [Nyomtatható kézikönyv](kiadas/AHEI_kezikonyv.pdf)
- [Kétoldalas infografika](kiadas/AHEI_infografikak.pdf)
- [Miért?](kiadas/AHEI_miert.png) · [Mit és hogyan?](kiadas/AHEI_mit_es_hogyan.png)

## A számok ellenőrzése

Python 3.10 vagy újabb és a beautifulsoup4 csomag szükséges. Töltsd le a [USDA SR Legacy 2018 CSV-adatokat](https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip). Az ellenőrzéshez a kicsomagolt sr_legacy_food.csv és food_nutrient.csv közös könyvtárát kell megadni.

```sh
python3 -m pip install beautifulsoup4
python3 audit/check.py /path/to/csv
```

A program a kézikönyv HTML-tábláira épít. Ellenőrzi a receptek energiaértékét, a napi tápanyagokat, a bevásárlólistát és a mikrotápanyag-átlagokat. A mintaétrend feltételezéseit a jelentés részletezi. Az ellenőrzés futásának eredménye az [audit könyvtárban](audit/eredmenyek.txt) található.
