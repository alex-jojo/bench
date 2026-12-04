

## Valve Action Rules
Each valve (V1/V2/V3) has fixed four-tank changes based on the comparison (HIGH/EQUAL/LOW) between its assigned tanks. For example, if V2 (B vs C) shows HIGH, apply its predefined change pattern to all four tanks. Valve effects are strictly limited to their assigned tanks:
- V1: A and B
- V2: B and C
- V3: C and D

## Comparison-Action Mapping
Each valve action must align with the comparison result:
- HIGH: adjust to reduce the higher side
- LOW: adjust to increase the lower side
- EQUAL: maintain balance or make minor adjustments

## Iterative Adjustment Strategy
1. Compare tank levels using HIGH/EQUAL/LOW for the valve's assigned pair
2. Select the valve that can make progress toward the goal
3. Apply the valve action and observe the new state
4. Repeat until the goal is reached or budget is exhausted
Use repeated valve actions for precise adjustments, as single actions may only produce -1, 0, or +1 changes per tank.

## Budget-Efficient Sequencing
Avoid repetitive valve use without progress tracking. If a valve action doesn't move the state closer to the goal, consider alternative valves that address remaining discrepancies. Do not use the same valve consecutively without re-evaluating tank comparisons. Alternate valves when multiple tanks need adjustment to prevent overshooting.
