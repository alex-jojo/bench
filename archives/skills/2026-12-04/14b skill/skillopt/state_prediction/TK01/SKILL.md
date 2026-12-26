

## Valve Effect Rules

Each valve applies specific changes to all four tanks based on the comparison of its assigned tanks:

- **V1 (A vs B)**
  - HIGH (A > B): [A+1, B-1, C+0, D+0]
  - EQUAL: [A+0, B+0, C+1, D-1]
  - LOW (A < B): [A-1, B+1, C+0, D+0]

- **V2 (B vs C)**
  - HIGH (B > C): [A+0, B+1, C-1, D+0]
  - EQUAL: [A+1, B+0, C+0, D-1]
  - LOW (B < C): [A+0, B-1, C+1, D+0]

- **V3 (C vs D)**
  - HIGH (C > D): [A+0, B+0, C+1, D-1]
  - EQUAL: [A+1, B-1, C+0, D+0]
  - LOW (C < D): [A+0, B+0, C-1, D+1]

## Incremental Adjustment Principle
Make single-step changes of -1, 0, or +1 to affected tanks through sequential valve operations, clamping values to zero if necessary.

## Directional Valve Mapping
- V1 (A-B): Use to increase A or decrease B
- V2 (B-C): Use to increase B or decrease C
- V3 (C-D): Use to increase C or decrease D
Always verify valve directionality matches the required adjustment.

## Valve Selection Strategy
Always first determine the required direction (increase/decrease) for each tank relative to the goal. Select valves that directly influence tanks needing adjustment, prioritizing those that move levels toward the target.
