

## Color-Key Mapping
Always use keys in the order K1=R, K2=B, K3=G for systematic color-based operations. Select keys based on card color matching inspection_colors.

## Key Selection Rule
1. For each color in the target configuration, identify its current positions
2. Select the key corresponding to the color with the most positional discrepancies
3. Prioritize keys with both cards in the same half (BOTH_LEFT/BOTH_RIGHT) over splits
4. For splits, alternate key usage to ensure balanced progress

## Positional Rearrangement Rule
1. For selected key's color, scan queue left-to-right to record card positions
2. Classify as:
   - BOTH_LEFT: positions 1-3
   - BOTH_RIGHT: positions 4-6
   - SPLIT: one in 1-3, one in 4-6
3. Apply corresponding rearrangement rule to bring cards closer to target positions

## Iterative Key Application
Repeatedly press the same key until its assigned color's cards reach the target configuration. Continue processing colors in K1→K2→K3 order as needed.
