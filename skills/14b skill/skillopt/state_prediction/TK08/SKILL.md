

## Valve Effect Rules

Each valve applies changes based on the comparison between its assigned tanks:

- **V1 (A vs B)**
  - HIGH (A > B): A decreases by 1, B increases by 1
  - EQUAL: No changes
  - LOW (A < B): A increases by 1, B decreases by 1

- **V2 (B vs C)**
  - HIGH (B > C): B decreases by 1, C increases by 1
  - EQUAL: No changes
  - LOW (B < C): B increases by 1, C decreases by 1

- **V3 (C vs D)**
  - HIGH (C > D): C decreases by 1, D increases by 1
  - EQUAL: No changes
  - LOW (C < D): C increases by 1, D decreases by 1

All changes from a single valve action occur simultaneously and only affect the tanks explicitly assigned to that valve.

## Valve-Tank Relationships
- V1 affects tanks A and B
- V2 affects tanks B and C
- V3 affects tanks C and D
Always select the valve that directly impacts the tanks needing adjustment.

## Valve Selection Based on Tank Comparisons
Always assess the comparison (HIGH, EQUAL, LOW) between a valve's assigned tanks before acting. Select valves that directly influence tanks requiring adjustment:
- V1 for A/B
- V2 for B/C
- V3 for C/D
Prioritize valves affecting multiple tanks needing changes for efficiency.

## Zero-Boundary Handling
Always ensure tank levels remain non-negative. If any tank level would go below zero after a valve operation, explicitly clamp it to zero as part of the adjustment process.
