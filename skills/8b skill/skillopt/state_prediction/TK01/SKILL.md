

## Valve Effect Application
1. For each valve, compare assigned tanks (V1: A vs B, V2: B vs C, V3: C vs D) using:
   - HIGH: left > right
   - EQUAL: left == right
   - LOW: left < right
2. Apply fixed four-tank changes based on comparison type for each valve (see system prompt for specifics).

## Budget Management
Always track remaining steps. If budget reaches zero without achieving goal, immediately terminate and report failure.

## Valve Selection Strategy
1. Calculate Manhattan distance to the goal for all possible valve actions and prioritize the one with the greatest distance reduction.
2. Prioritize valves affecting tanks not meeting the goal's target levels.
3. Avoid using the same valve consecutively unless necessary to correct an imbalance.
4. If steps are limited, prioritize actions with the most significant impact on the goal.

## Iterative Adjustment
Apply valves sequentially, using each step's outcome to inform the next action. Monitor budget usage per step and repeat valve operations as needed until the goal is achieved or the budget is exhausted.
