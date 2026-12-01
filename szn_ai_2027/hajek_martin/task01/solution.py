import sys
from collections.abc import Iterable, Iterator
from itertools import combinations, islice


MAX_NUMBERS = 100_000


def solution(numbers: Iterable[int]) -> int:
    """Return the size of the largest group that shares a digit in every pair."""
    # Index je číslice. Hodnota je počet vstupních čísel s touto číslicí.
    digit_counts = [0] * 10
    # Slovník drží počty výskytů dvojic různých číslic.
    # Na pořadí nezáleží: 12 i 21 mají klíč (1, 2).
    pair_counts: dict[tuple[int, int], int] = {}
    count = 0

    for count, number in enumerate(numbers, start=1):
        if count > MAX_NUMBERS:
            raise ValueError(f"Expected at most {MAX_NUMBERS} numbers.")
        if not isinstance(number, int) or not 10 <= number <= 99:
            raise ValueError(f"Number {count} must be an integer from 10 to 99.")

        tens, ones = divmod(number, 10)
        digit_counts[tens] += 1
        if tens != ones:
            digit_counts[ones] += 1
            pair = (min(tens, ones), max(tens, ones))
            pair_counts[pair] = pair_counts.get(pair, 0) + 1

    if count == 0:
        raise ValueError("Expected at least one number.")

    # Do best uložíme nejvyšší počet výskytů jedné číslice, ne číslici samotnou.
    best = max(digit_counts)

    # Vytváříme trojice číslic od 0 do 9 bez opakování. Každou zkusíme jen jednou.
    # Šlo by procházet jen trojice číslic, které se ve vstupu skutečně vyskytují.
    # Kvůli jednoduchosti ponecháváme všech 120 trojic; jejich počet je konstantní.
    for a, b, c in combinations(range(10), 3):
        # Sečteme počty výskytů tří dvojic, které lze z trojice vytvořit.
        # Každé dvě z těchto dvojic mají společnou číslici.
        size = (
            pair_counts.get((a, b), 0)
            + pair_counts.get((a, c), 0)
            + pair_counts.get((b, c), 0)
        )
        # Pokud trojice dá větší skupinu, uložíme její velikost do best.
        best = max(best, size)

    return best


def _parse_arguments(arguments: Iterable[str]) -> Iterator[int]:
    for position, argument in enumerate(arguments, start=1):
        if len(argument) != 2 or not argument.isascii() or not argument.isdecimal():
            raise ValueError(f"Argument {position} must be an integer from 10 to 99.")
        yield int(argument)


def main() -> int:
    try:
        result = solution(_parse_arguments(islice(sys.argv, 1, None)))
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
