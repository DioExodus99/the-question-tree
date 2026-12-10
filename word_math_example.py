"""Enumerate the two readings of the singer question in the thesis."""
from collections import Counter
from itertools import product


def readings(chart):
    jo_c, jo_g, sam_c, sam_g = chart
    each_has_a_note = (jo_c or jo_g) and (sam_c or sam_g)
    there_is_a_shared_note = (jo_c and sam_c) or (jo_g and sam_g)
    return each_has_a_note, there_is_a_shared_note


if __name__ == "__main__":
    counts = Counter(readings(chart) for chart in product((False, True), repeat=4))
    print("Each singer has a note | One note is shared | Charts")
    for each, shared in product((True, False), repeat=2):
        print(f"{each!s:22} | {shared!s:18} | {counts[each, shared]}")
