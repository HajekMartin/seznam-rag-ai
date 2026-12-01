# Seznam AI RAG 2027

Tento repozitář obsahuje řešení domácího úkolu pro výběrové řízení na pozici **Python programátor / Seznam AI RAG** ve společnosti Seznam.cz. Zadání obsahuje programátorskou úlohu a krátkou analýzu systému pro vyhledávání.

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

Archiv pro odevzdání vytvoříš z kořene repozitáře:

```sh
tar --exclude='__pycache__' -cJf szn_ai_2027-hajek_martin.tar.xz szn_ai_2027
tar -tJf szn_ai_2027-hajek_martin.tar.xz
```

Archiv má obsahovat pouze strom `szn_ai_2027/hajek_martin/` a výstupy obou úkolů. Kořenové README, `AGENTS.md` a PDF slouží jen pro práci v repozitáři.
