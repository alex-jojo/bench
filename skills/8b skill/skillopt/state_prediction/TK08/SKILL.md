

## Valve Selection Rule
When selecting valves, first compare assigned tanks (V1: A-B, V2: B-C, V3: C-D) using HIGH/EQUAL/LOW criteria. Prioritize valves that address tanks with the largest discrepancies from the goal state by calculating absolute differences between current and target levels for each tank.

## Budget Optimization Rule
Track remaining budget strictly. Prioritize valves that make the most progress toward the goal state per step - if any tank requires more than 1 step to correct, choose valves that reduce target discrepancies most effectively while conserving budget.

## Valve Application Strategy
Iteratively apply the same valve multiple times to achieve incremental level changes, then switch to other valves based on HIGH/EQUAL/LOW comparisons of assigned tanks.

For interconnected tank systems, alternate between adjacent valves (V1-V2, V2-V3) to systematically adjust connected tanks while using level comparisons to guide the sequence.
