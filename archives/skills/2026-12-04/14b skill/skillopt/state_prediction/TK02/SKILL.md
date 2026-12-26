

## Valve Selection Rules
Before opening any valve, **first compare the assigned tanks**:
- For V1: Compare A and B
- For V2: Compare B and C
- For V3: Compare C and D
Use this comparison to determine the appropriate valve action (HIGH/EQUAL/LOW) that will move the system toward the goal state. Prioritize valves that directly influence tanks needing adjustment based on discrepancies with the goal.

## Valve Action Rules
Before opening a valve, compare the assigned tanks (V1: A vs B, V2: B vs C, V3: C vs D) to determine the comparison state (HIGH, EQUAL, or LOW). Apply the fixed tank-level changes corresponding to the valve and comparison state. Always verify the comparison state matches the actual tank values before acting.

## Deterministic Change Patterns
Each valve has a fixed four-tank change pattern for each comparison state. These patterns must be applied exactly as observed in the environment, without deviation. For example, V1's changes depend solely on A vs B comparison, and so on for other valves.

## Zero-Boundary Enforcement
After applying changes from a valve, set any tank level below zero to exactly zero. This must be done simultaneously for all tanks affected by the valve action.
