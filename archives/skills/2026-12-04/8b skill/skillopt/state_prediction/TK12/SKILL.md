

## Valve Selection Strategy
1. For each valve, compare assigned tanks (V1: A vs B, V2: B vs C, V3: C vs D) using HIGH/EQUAL/LOW
2. Prioritize valves that most directly reduce differences between current and target states
3. Track remaining budget to avoid premature exhaustion
4. Avoid redundant operations that don't contribute to goal progress

## Tank Comparison Rules
- V1: If A > B → decrease A; if A < B → increase B
- V2: If B > C → decrease B; if B < C → increase C
- V3: If C > D → decrease C; if C < D → increase D
- Always apply changes simultaneously to all assigned tanks

## Iterative Adjustment
Apply valves sequentially, verifying state changes after each action. Make incremental adjustments toward the goal state while preserving budget for subsequent steps.

## Budget Efficiency
Execute actions within remaining budget, prioritizing steps that directly contribute to goal achievement while maintaining flexibility for multiple adjustments.
