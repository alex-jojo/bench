

## Position Detection
1. For each key, identify both cards of its color
2. Classify positions as BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (cross-half)
3. Verify positions before selecting keys

## Action Efficiency
1. Verify each action changes the queue; if not, switch keys to avoid redundant actions
2. Track card positions for each color to ensure all required swaps are completed within the budget

## Key Selection Strategy
1. Use K1 for blue (B) when cards are in positions 4-6
2. Use K3 for red (R) when cards are in positions 1-3
3. Use K2 for green (G) when cards are split between halves
4. Prioritize keys required for the goal state's color mismatch

Process colors in K1→K2→K3 order. For each color, repeatedly apply the corresponding key until both cards are in correct positions using BOTH_LEFT/BOTH_RIGHT/SPLIT rearrangement rules.
