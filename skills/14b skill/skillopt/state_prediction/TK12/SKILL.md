

## Valve Effect Rules

Each valve's action depends on the comparison between its assigned tanks before opening:

- **V1 (A vs B)**:
  - HIGH (A > B): A-1, C+1, D-1
  - EQUAL (A = B): A-1
  - LOW (A < B): A-1, C+1

- **V2 (B vs C)**:
  - HIGH (B > C): B-1, C+1, D-1
  - EQUAL (B = C): B-1
  - LOW (B < C): B-1, C+1

- **V3 (C vs D)**:
  - HIGH (C > D): C-1, D+1
  - EQUAL (C = D): C-1
  - LOW (C < D): C-1, D+1

## Core Adjustment Principles

1. **Iterative Refinement**: Use multiple sequential valve operations to approach the target state incrementally rather than attempting single-step solutions.

2. **Valve Selection Logic**: Choose valves based on the comparison of their assigned tank pairs (HIGH/EQUAL/LOW) to determine the direction of adjustment.

3. **Safety Constraints**: Always ensure no tank level falls below zero after any valve operation.

4. **State Re-evaluation**: After each valve action, re-examine the current water levels and comparison states to inform the next action selection.

## Zero Boundary Awareness
Always ensure adjustments don't result in negative tank levels. If a change would cause a level to drop below zero, adjust the valve operation to set the value to zero explicitly.

## Valve-Tank Mapping Rules
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

Always select the valve that directly impacts the tank(s) needing adjustment. For example:
- To adjust A: use V1
- To adjust B: use V1 or V2
- To adjust C: use V2 or V3
- To adjust D: use V3
