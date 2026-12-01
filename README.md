# Seznam AI RAG 2027

Tento repozitář obsahuje řešení domácího úkolu pro výběrové řízení na pozici **Python programátor / Seznam AI RAG** ve společnosti Seznam.cz. Zadání obsahuje programátorskou úlohu a krátkou analýzu systému pro vyhledávání.

## Pracovní pozice

**Python Developer pro RAG tým AI Asistenta** · Seznam.cz, a.s. · plný úvazek

Shrnutí nabídky k 1. prosinci 2026: Tým vyvíjí v Pythonu backend Seznam Asistenta. Připravuje a indexuje data, ladí vyhledávání v Elasticsearch a vybírá, které podklady předat jazykovému modelu. Cílem je rychle dodat relevantní kontext bez plýtvání tokeny.

Služby běží v Kubernetes ve více datových centrech. Tým používá Linux, GitLab a Argo CD. Pro sledování provozu využívá Prometheus, Grafanu, Kibanu a OpenTelemetry.

Od kandidáta se čeká znalost Pythonu a základů RAG, například vektorového vyhledávání a dělení textu na úryvky. Důležité je umět vysvětlit vlastní návrh a posoudit jeho dopad na přesnost, dobu odezvy a spotřebu zdrojů.

Zdroje: [Původní inzerát na Jobs.cz](https://www.jobs.cz/fp/seznam-cz-a-s-229258/2001528430/) · [Kariéra v Seznamu](https://o-seznam.cz/kariera/500723-python-developer-pro-rag-tym-ai-asistenta-junior-medior/)

## Úkoly

| Úkol | Obsah | Výstup |
| --- | --- | --- |
| [task01](szn_ai_2027/hajek_martin/task01/README.md) | Najít největší skupinu dvouciferných čísel, ve které má každá dvojice společnou číslici. | `solution.py` a `README.md` |
| [task02](szn_ai_2027/hajek_martin/task02/README.md) | Navrhnout, jak RAG určí záměr dotazu, vybere datové zdroje a předá výsledky chatbotu. | `README.md` s implementační analýzou |

## Struktura repozitáře

```text
.
├── README.md
├── AGENTS.md
├── tests/
│   └── test_task01.py
├── docs/
│   └── szn_rag_2027-zadani.pdf
└── szn_ai_2027/
    └── hajek_martin/
        ├── task01/
        │   ├── README.md
        │   └── solution.py
        └── task02/
            └── README.md
```

[Originální zadání (PDF)](docs/szn_rag_2027-zadani.pdf) je zdroj požadavků. [AGENTS.md](AGENTS.md) obsahuje pravidla pro práci na řešení.

## Spuštění a odevzdání

Úlohu `task01` lze z kořene repozitáře spustit na Linuxu s Pythonem 3.15 a bez externích závislostí:

```sh
python3.15 szn_ai_2027/hajek_martin/task01/solution.py 10 11 12
# 3
```

`task02` je textová analýza a nic se u něj nespouští.

## Testy

Z kořene repozitáře spusť testy úlohy `task01` bez instalace dalších knihoven:

```sh
python3.15 -B -m unittest discover -s tests -v
```

Test CLI se 100 000 argumenty běží jen na Linuxu. Testy nejsou součástí archivu k odevzdání.

## Archiv k odevzdání

Hotový archiv: [szn_ai_2027-hajek_martin.tar.xz](release/szn_ai_2027-hajek_martin.tar.xz).

Po změně souborů k odevzdání spusť z kořene repozitáře:

```sh
python3 scripts/package_submission.py
python3 scripts/package_submission.py --check
```

Na Windows použij `python`, pokud nemáš příkaz `python3`. Skript uloží tři soubory ze zadání do archivu v `release/`. GitHub Actions při změně odevzdávaných souborů ověří, že uložený archiv odpovídá jejich obsahu.
