# Package Sorting System

This project implements a function to classify packages in a robotic automation factory based on their size and weight.

## Sorting Rules

A package is classified using the following criteria:

### Bulky
A package is bulky if:
- Volume ≥ 1,000,000 cm³
OR
- Any dimension ≥ 150 cm

### Heavy
A package is heavy if:
- Mass ≥ 20 kg

### Dispatch Rules

| Condition | Result |
|----------|--------|
| Not bulky and not heavy | STANDARD |
| Bulky OR heavy | SPECIAL |
| Bulky AND heavy | REJECTED |

## Function

```python
sort(width, height, length, mass)