

## Incremental Adjustment
Apply changes through sequential valve operations, making small adjustments that bring the system closer to the target state with each step. Monitor progress toward the goal while conserving budget.

## Tank Comparison Check
Before opening any valve:
1. Compare the two tanks it connects
2. If left > right: opening decreases left, increases right
3. If left < right: opening increases left, decreases right
4. If equal: opening has no effect on those tanks
5. Use this to determine the direction of change for accurate valve operation

## Valve Selection Strategy
When selecting a valve:
1. Prioritize valves corresponding to target tanks (V1 for A/B, V2 for B/C, V3 for C/D)
2. Choose the valve creating the most progress toward the goal, considering comparison outcomes (HIGH/EQUAL/LOW)
3. With remaining budget ≤2, only use valves guaranteeing progress
4. If multiple valves are equally effective, prioritize the one with the lowest remaining budget cost

## Budget & Valve Usage
Track remaining budget strictly:
1. Subtract 1 after each valve operation
2. Stop immediately if budget reaches zero
3. For each target tank:
   - Repeatedly open the corresponding valve
   - Until its level matches the goal
   - Considering fixed changes per comparison case
