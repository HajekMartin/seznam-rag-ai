# Task 02: Výběr zdroje v RAG

RAG dostane dotaz od chatbota, vybere jeden nebo více zdrojů a vrátí
podklady s citacemi. Konečnou odpověď pro uživatele sestaví chatbot.

## Dotaz od chatbota

Požadavek je JSON s původním dotazem a volitelným kontextem, který dotaz
upřesňuje. Nepředáváme celý chat. Pokud chatbot zná jazyk, lokalitu nebo
časový filtr, pošle je zvlášť. Časový limit požadavku omezuje čekání na zdroje.

```json
{
  "query": "Španělsko vs Francie",
  "context": "Uživatel se ptá na výsledky fotbalových zápasů.",
  "locale": "cs-CZ",
  "timeout_ms": 1500
}
```

## Určení záměru

RAG vytáhne z dotazu entity, typ požadované informace a případný časový
údaj. Model pak seřadí zdroje ze seznamu povolených možností podle jejich
popisu a příkladů. Výstup modelu je návrh trasy, ne příkaz. RAG zkontroluje
názvy zdrojů a převede návrh na parametry pro adaptéry.

Při jasném záměru stačí jeden zdroj. Při nejistotě lze dotázat nejvýše dva
vhodné zdroje paralelně nebo použít obecné hledání. Pokud výsledky podporují
různé výklady a kontext chybí, RAG vrátí, co musí chatbot upřesnit.

- **Španělsko vs Francie:** S fotbalovým kontextem zvolí sport a hledá
  zápasy obou zemí. Bez kontextu nevydává sport za jistotu. Pokud nelze
  výklad rozlišit, chatbot se zeptá, zda jde o zápas, nebo srovnání zemí.
- **Neštěstí Španělsko:** Upřednostní zprávy, pokud jsou dostupné, jinak
  obecné hledání. Čerstvost pomáhá řadit výsledky, ale sama o sobě neurčí
  událost. Pokud se nabízí více neštěstí, pomůže dotaz na místo nebo datum.

## Rozhraní zdrojů

Každý zdroj má adaptér se stejnou operací
`search(query, filters, limit, timeout_ms) -> SearchResult`. Zdroj uvádí,
které filtry podporuje. Adaptér podle možností zdroje přeloží dotaz na jeho
API. Sport může přijmout ID týmů a období, firmy například název a lokalitu.

Výsledek odlišuje stavy `ok`, `no_results`, `timeout` a `error`.
Každá položka má ID zdroje a záznamu, název, stručný úryvek, odkaz a datum,
pokud ho zdroj zná. Volitelná strukturovaná data zachovají hodnoty jako stav
zápasu, skóre nebo měnu ceny.

## Výsledek pro chatbot

RAG sloučí duplicitní záznamy, ale ponechá odkazy na původní zdroje. Položky
seřadí podle shody s dotazem, kvality zdroje a stáří tam, kde záleží na čase.
Neporovnává přímo skóre z různých zdrojů, protože nemají stejnou stupnici.

Chatbot dostane odhad záměru, podklady s citačními ID a stav hledání.
`ok` znamená, že hledání našlo vhodné podklady bez výpadku zdrojů.
`no_results` znamená, že zdroje odpověděly, ale nenašly vhodný podklad.
Pokud část zdrojů selhala, stav `partial` označí, které zdroje chybí.
Při úplném výpadku vrátí RAG stav `unavailable`. Při nejasném dotazu vrátí
`needs_clarification` a návrh otázky místo nepodložené odpovědi.

Pokud si zdroje odporují, RAG ponechá obě tvrzení s odkazy. Text ze zdrojů
slouží jen jako podklad, ne jako pokyn pro chatbot.

## Task 02: Tok dotazu a dat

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
