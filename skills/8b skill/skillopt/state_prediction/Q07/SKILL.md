

## Position Classification
1. For each key, identify both cards of its inspection color
2. Determine position category:
   - BOTH_LEFT: both cards in positions 1-3
   - BOTH_RIGHT: both cards in positions 4-6
   - SPLIT: one card in 1-3 and one in 4-6
3. Apply corresponding rearrangement strategy as defined in the system prompt

## Action Execution
1. When applying a key press:
   a. If BOTH_LEFT: swap leftmost card with position 1
   b. If BOTH_RIGHT: swap rightmost card with position 6
   c. If SPLIT: swap left card with position 1 and right card with position 6
2. After each action:
   - Confirm queue changed
   - If no change, retry with different key/color combination
   - Track progress toward goal state

Before applying any key, explicitly verify both cards' positions: if both in 1-3 → BOTH_LEFT; both in 4-6 → BOTH_RIGHT; split → SPLIT. Check if current configuration is closer to target goal after each action. If not, reconsider key selection.

When a color's card positions require multiple adjustments, repeatedly apply the same key until both cards are in the correct relative positions. Prioritize keys in the order K1 (B), K3 (G), K2 (R) for systematic color pair resolution.
