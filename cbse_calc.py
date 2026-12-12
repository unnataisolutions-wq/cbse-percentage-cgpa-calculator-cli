#!/usr/bin/env python3
"""CBSE Best-of-5 Percentage & CGPA Calculator CLI — Unnat AI Learning."""
import sys


def best_of_5(english: float, others: list[float]) -> tuple[float, float]:
    top4 = sorted(others, reverse=True)[:4]
    total = english + sum(top4)
    denom = 100.0 * (1 + len(top4))
    return total, round((total / denom) * 100.0, 2)


if __name__ == "__main__":
    print("CBSE Percentage Calculator Web Tool: https://unnatailearning.com/cbse-percentage-calculator")
    if len(sys.argv) >= 6:
        marks = [float(x) for x in sys.argv[1:]]
        tot, pct = best_of_5(marks[0], marks[1:])
        print(f"Best-of-5: {tot} -> {pct}%")
