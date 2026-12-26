

## Valve Selection Strategy
When choosing a valve, first compare the assigned tanks' levels. Select the valve that creates the most progress toward the goal while respecting the comparison state (HIGH/EQUAL/LOW) and addresses the most critical tank discrepancy (highest absolute difference from goal).

## Valve Selection Strategy
Always choose valves based on their assigned tank pairs: V1 for A/B, V2 for B/C, V3 for C/D. This ensures targeted adjustments for the specific tanks needing modification.

## Valve Order Strategy
Apply valves in sequence V3 → V2 → V1 to systematically adjust rightmost tanks first, then middle, then leftmost. Prioritize valves affecting tanks closest to their target states first.

## Budget Monitoring Rule
Track remaining budget steps and avoid actions that do not reduce the total tank discrepancy from the goal. Before each action, verify if remaining steps can achieve the goal; if not, prioritize operations that make the most significant progress toward the target state while ensuring the action does not exceed the budget.
