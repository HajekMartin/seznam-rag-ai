# Task 01: Největší skupina čísel

Cílem je vybrat co nejvíce dvouciferných čísel tak, aby každá dvojice ve skupině měla alespoň jednu společnou číslici. Výsledkem je velikost skupiny.

## Spuštění

Ze složky `task01`, na Linuxu s Pythonem 3.15:

```sh
python3.15 solution.py 10 11 12
# 3
```

CLI přijímá 1 až 100 000 argumentů ve tvaru `10` až `99`. Na stdout vypíše
jen výsledek. Při chybě nechá stdout prázdný, vypíše zprávu na stderr a skončí
s kódem 1. Nepotřebuje žádné externí knihovny.

```python
from solution import solution

assert solution([10, 11, 12, 91]) == 4
assert solution([12, 23, 13]) == 3
```

Funkce přijímá iterovatelný vstup celých čísel ze stejného rozsahu. Při
neplatném vstupu vyvolá `ValueError`.

## Proč řešení funguje

Každé číslo zastoupí množina jeho číslic. Například `12` a `21` mají stejnou
množinu, ale ve vstupu se počítají zvlášť. Během jednoho průchodu spočítáme
výskyty každé číslice a každé neuspořádané dvojice různých číslic.

Platná skupina má jednu ze dvou podob:

1. **Všechny prvky mají společnou číslici.** Pak můžeme vybrat všechny vstupy
   s touto číslicí. To zahrnuje i čísla jako `11`, která mají jen jednu
   různou číslici.
2. **Skupina nemá společnou číslici.** Vybereme dvě různé množiny ze skupiny.
   Musí mít tvar `{a, b}` a `{a, c}`. Jinak by se neprotínaly nebo by
   jednoprvková množina nutila všechny prvky sdílet stejnou číslici.
   Některá množina neobsahuje `a`. Aby se protínala s oběma, musí to být
   `{b, c}`. Každá množina, která se protíná se všemi třemi, musí být
   jednou z těchto tří dvojic. Všechny jejich výskyty lze vybrat společně.

Projdeme všech 10 číslic a 120 trojic různých číslic. Vrátíme největší počet.
Pro `N` vstupů je časová složitost **O(N)**. Počítadla mají nejvýše
10 + 45 položek, takže pomocná paměť je **O(1)** mimo samotný vstup.
