

## Valve Prioritization Strategy
Always prioritize valves that directly affect tanks requiring the most adjustment:
- Use V1 for A/B adjustments
- Use V2 for B/C adjustments
- Use V3 for C/D adjustments
Select the valve that impacts the tank(s) furthest from their target values.

## Directional Adjustment Rules
Before opening a valve:
1. Compare current state to goal for affected tanks
2. If left tank is HIGH relative to right, expect a -1 adjustment
3. If left is LOW, expect a +1 adjustment
4. Use this to predict the most effective valve action

When adjusting a tank:
- If current level < target: Use valves that increase the tank
- If current level > target: Use valves that decrease the tank
- If equal: Maintain current state unless further adjustments are needed for other tanks

## Budget Management
Track progress toward each tank's target. If a valve action would not bring any tank closer to its target, skip that action to preserve steps for critical adjustments. Prioritize actions that:
- Directly address the largest discrepancies
- Avoid unnecessary adjustments to already-correct tanks
- Leave room for final corrections in later steps

## Iterative Adjustment
Apply valve actions iteratively, repeating operations when necessary to gradually approach target levels while monitoring intermediate results.
