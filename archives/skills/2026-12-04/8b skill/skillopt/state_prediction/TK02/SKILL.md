

## Valve Selection Rule
1. For each valve, compare assigned tanks (V1: A-B, V2: B-C, V3: C-D) using HIGH/EQUAL/LOW
2. Select valve with comparison that maximizes progress toward goal state
3. Prioritize valves that most reduce absolute differences between current levels and target levels for affected tanks

## Budget Management Rule
1. Track remaining budget
2. Only perform actions that reduce distance to goal
3. If budget < 2, prioritize critical tank adjustments that address largest discrepancies first

Repeat valve actions based on observed outcomes until the goal is achieved

When multiple valves could achieve progress, choose the one that maximizes remaining budget efficiency by addressing the largest discrepancies first.
