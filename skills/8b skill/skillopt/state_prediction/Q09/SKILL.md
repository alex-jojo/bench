

## Position-Based Action Selection
Before pressing a key, always:
1. Identify the color assigned to the key (e.g., K1=R)
2. Find both cards of that color in the current queue
3. Determine their positions:
   - BOTH_LEFT: both in positions 1-3
   - BOTH_RIGHT: both in positions 4-6
   - SPLIT: one in each half
4. Apply the corresponding action type (BOTH_LEFT/BOTH_RIGHT/SPLIT) for optimal rearrangement

## Key Rotation Strategy
Always apply keys in the order K1 → K2 → K3 for color-based operations. This systematic approach ensures all color pairs are addressed in a predictable sequence.

Start by using K1 to address the R cards first, then proceed with K2 (B) and K3 (G) in sequence to handle remaining colors.

Repeat the same key multiple times if cards are in a split position or require further adjustment. After each action, verify card positions to determine the next key selection and rearrangement strategy.
