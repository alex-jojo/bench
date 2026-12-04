

## Valve Operation Rules

Each valve applies specific changes based on the comparison state of its assigned tanks:

- **V1 (A-B)**
  - HIGH (A > B): A -= 1, B += 1
  - EQUAL: A += 1, B -= 1
  - LOW (A < B): A += 1, B += 1

- **V2 (B-C)**
  - HIGH (B > C): B -= 1, C += 1
  - EQUAL: B += 1, C -= 1
  - LOW (B < C): B += 1, C += 1

- **V3 (C-D)**
  - HIGH (C > D): C -= 1, D += 1
  - EQUAL: C += 1, D -= 1
  - LOW (C < D): C += 1, D += 1

Always clamp values to ≥ 0 after changes.

## Valve Selection Rules
Always compare the assigned tanks **before** opening a valve. Use HIGH, LOW, or EQUAL to determine the correct valve action based on the comparison result.

## Terminal Check
Before executing a valve action, verify if the current state matches the goal. If so, terminate immediately to conserve budget.

## Iterative Adjustment
After each valve operation, re-evaluate the current state and comparison results before selecting the next action. Avoid repeating the same valve without reassessing the system state.
