

## Valve Effect Application Rules
When applying a valve's effect:
1. Compare the assigned tanks (e.g., B vs C for V2)
2. Determine the comparison result (HIGH/EQUAL/LOW)
3. Apply the valve's **predefined** four-tank change pattern
4. **Only** modify the tanks explicitly assigned to the valve
5. Clamp negative values to zero after all changes

## Valve Effect Rules
Each valve applies specific changes based on the comparison between its assigned tanks:

- **V1 (A vs B)**:
  - HIGH (A > B): A decreases by 1, B increases by 1
  - EQUAL: No change
  - LOW (A < B): A increases by 1, B decreases by 1

- **V2 (B vs C)**:
  - HIGH (B > C): B decreases by 1, C increases by 1
  - EQUAL: No change
  - LOW (B < C): B increases by 1, C decreases by 1

- **V3 (C vs D)**:
  - HIGH (C > D): C decreases by 1, D increases by 1
  - EQUAL: No change
  - LOW (C < D): C increases by 1, D decreases by 1

Changes are applied simultaneously, with negative values clamped at 0.

## Valve-Specific Tank Constraints
Each valve affects only its assigned tanks:
- **V1** modifies **A and B** only
- **V2** modifies **B and C** only
- **V3** modifies **C and D** only

**Never** alter tanks outside the valve's assigned scope during state transitions.

## Iterative Adjustment Principle
Make incremental changes by repeatedly using the same valve until the target level is reached. Each valve operation can only change levels by -1, 0, or +1, so multiple steps may be needed for significant adjustments.
