# Seznam AI RAG 2027

Tento repozitář připravuji jako řešení domácího úkolu pro výběrové řízení na pozici **Python programátor / Seznam AI RAG** ve společnosti Seznam.cz. Zadání obsahuje programátorskou úlohu a krátkou analýzu systému pro vyhledávání.

**Stav:** Struktura pro odevzdání je připravená. Implementace `task01` a analýza `task02` zatím nejsou hotové.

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
├── docs/
│   └── szn_rag_2027-zadani.pdf
└── szn_ai_2027/
    └── hajek_martin/
        ├── task01/
        │   ├── README.md
        │   └── solution.py  (vznikne při implementaci)
        └── task02/
            └── README.md
```

[Originální zadání (PDF)](docs/szn_rag_2027-zadani.pdf) je zdroj požadavků. [AGENTS.md](AGENTS.md) obsahuje pravidla pro práci na řešení.

## Spuštění a odevzdání

Po doplnění implementace bude možné z kořene repozitáře spustit `task01` na Linuxu s Pythonem 3.15 a bez externích závislostí:

```sh
python3.15 szn_ai_2027/hajek_martin/task01/solution.py 10 11 12
```

`task02` je textová analýza a nic se u něj nespouští.

Po dokončení obou úkolů spusť z kořene repozitáře:

```sh
tar -cJf szn_ai_2027-hajek_martin.tar.xz szn_ai_2027
tar -tJf szn_ai_2027-hajek_martin.tar.xz
```

Archiv má obsahovat pouze strom `szn_ai_2027/hajek_martin/` a výstupy obou úkolů. Před balením zkontroluj, že v tomto stromu nejsou pracovní soubory ani `__pycache__/`. Kořenové README, `AGENTS.md` a PDF slouží jen pro práci v repozitáři.
