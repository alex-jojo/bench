

## Iterative Valve Application
Repeat valves for incremental adjustments. Use the order V3 → V2 → V1 to systematically address tanks C/D, B/C, and A/B while leveraging comparison results (HIGH/EQUAL/LOW) for decision-making.

## Valve Effect Rule
For each comparison result:
- HIGH: Decrease left tank, increase right tank
- EQUAL: Keep both tanks unchanged
- LOW: Increase left tank, decrease right tank
Apply these changes to all tanks simultaneously.

## Valve Comparison Rule
When selecting a valve, compare its assigned tanks (V1: A-B, V2: B-C, V3: C-D). Use HIGH if left > right, EQUAL if equal, LOW if left < right. This determines the valve's effect.

## Budget Optimization Rule
Track remaining budget and prioritize valves that directly impact goal tanks. If steps exceed 75% of budget, prioritize valves that make the most progress toward the goal state. Avoid redundant operations that don't advance toward the target state.
