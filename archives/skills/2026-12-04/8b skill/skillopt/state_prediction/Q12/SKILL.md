

## Color Prioritization
Use keys in the order K1 (blue) → K2 (green) → K3 (red) to systematically address each color's card positions. This sequence aligns with inspection_colors and ensures comprehensive coverage.

## Positional Analysis
Before each press, determine if target cards are BOTH_LEFT (positions 1-3), BOTH_RIGHT (positions 4-6), or SPLIT (one in each half). Apply rearrangement strategies based on this state to minimize redundant actions.

Before applying key action:
1. Identify both cards of key's color
2. Determine position state (BOTH_LEFT/BOTH_RIGHT/SPLIT) relative to target configuration
3. Only proceed if action will change queue state
4. Prioritize keys whose colors appear in target configuration's required order

If action doesn't alter queue state:
- Skip action
- Select next key with most impactful position change based on target requirements
