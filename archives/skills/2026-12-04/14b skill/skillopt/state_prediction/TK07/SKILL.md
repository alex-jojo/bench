

## Valve Effect Rules
Each valve applies fixed changes based on the comparison between its assigned tanks:

- **V1 (A-B)**:
  - HIGH: A-1, B+1, C+0, D+0
  - EQUAL: A+0, B+0, C+0, D+0
  - LOW: A+1, B-1, C+0, D+0

- **V2 (B-C)**:
  - HIGH: B-1, C+1, A+0, D+0
  - EQUAL: A+0, B+0, C+0, D+0
  - LOW: B+1, C-1, A+0, D+0

- **V3 (C-D)**:
  - HIGH: C-1, D+1, A+0, B+0
  - EQUAL: A+0, B+0, C+0, D+0
  - LOW: C+1, D-1, A+0, B+0

Changes happen simultaneously. If any tank would go below zero, set to zero.

## Targeted Valve Selection
Choose valves that directly affect the tanks requiring adjustment: V1 for A/B, V2 for B/C, and V3 for C/D, based on current state and goal differences.

## Incremental Adjustment Rules
Apply changes in steps of ±1 or 0. If any tank level would drop below zero, clamp it to zero after each valve operation. Use repeated valve applications for controlled adjustments.

## Iterative Refinement
After each valve operation, reassess the current state relative to the goal and continue applying the most effective valve until the target is reached.
