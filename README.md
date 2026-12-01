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

### Task 02: Tok dotazu a dat

Plné šipky ukazují, co si části aplikace předají při dotazu. Přerušované šipky ukazují, odkud berou už uložená data. Technologie a výsledky jsou příklady.

```mermaid
flowchart TD
    accTitle: Od dotazu v chatu k odpovědi s citací
    accDescr: Backend spojí nový dotaz s kontextem z historie. Router vybere zdroj. Databáze vrátí fakta, chatbot z nich sestaví odpověď. Pokud záměr není jasný, chatbot se doptá bez hledání.

    Chat["Nová zpráva v chatu<br/>„Španělsko vs Francie“"]
    History[("Historie chatu<br/>„Zajímají mě výsledky Eura 2024.“")]
    Backend["Chatový backend · Python / FastAPI<br/>Model shrne historii: výsledky fotbalového Eura 2024"]
    Router{"RAG router · jazykový model<br/>Rozpozná záměr a vybere povolený zdroj"}

    Sport["Sportovní adaptér · SQL<br/>Najde ID týmů a vyhledá zápas"]
    Matches[("PostgreSQL<br/>Týmy, zápasy, skóre a odkazy")]
    News["Zpravodajský adaptér<br/>Převede dotaz na vektor"]
    Index[("Elasticsearch<br/>Hledá podle slov i podobnosti vektorů")]
    Ingest["Příprava zpráv předem<br/>Články → úryvky → vektory"]
    Ask["Chatbot se doptá<br/>„Myslíš zápas, nebo srovnání zemí?“<br/>Databázi nevolá."]

    Evidence["RAG sjednotí nalezená fakta<br/>Přidá citační ID a zachová odkaz"]
    Reply["Chatbot · jazykový model<br/>Formuluje odpověď z podkladů<br/>„Španělsko vyhrálo 2:1. [S1]“"]

    Chat -->|Původní dotaz| Backend
    History -.->|Předchozí zpráva od uživatele| Backend
    Backend -->|JSON: dotaz a kontext| Router
    Router -->|Sport: týmy a turnaj| Sport
    Sport -->|SQL dotaz na zápas| Matches
    Router -->|Zprávy: neštěstí Španělsko| News
    News -->|Text a vektor dotazu| Index
    Ingest -.->|Uložené úryvky a vektory| Index
    Router -->|Záměr nejasný| Ask
    Matches -->|Skóre, datum a odkaz| Evidence
    Index -->|Úryvek a odkaz| Evidence
    Evidence -->|Podklady s citacemi| Reply
```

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

Archiv pro odevzdání vytvoříš z kořene repozitáře:

```sh
tar --exclude='__pycache__' -cJf szn_ai_2027-hajek_martin.tar.xz szn_ai_2027
tar -tJf szn_ai_2027-hajek_martin.tar.xz
```

Archiv má obsahovat pouze strom `szn_ai_2027/hajek_martin/` a výstupy obou úkolů. Kořenové README, `AGENTS.md` a PDF slouží jen pro práci v repozitáři.
