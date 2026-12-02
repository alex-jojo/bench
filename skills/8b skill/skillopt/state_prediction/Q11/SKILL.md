

Use keys based on their color assignments (K1:R, K2:G, K3:B) to identify target cards. Check both card positions to determine rearrangement type (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Color-Order Processing
Address colors in sequence (K1→K2→K3) to systematically refine queue configurations.

## Iterative State Refinement
After each action, reassess the queue state and adjust subsequent moves to progressively approach the target configuration.

## Position Classification Rule
1. For selected key, identify both cards of its color in the current queue
2. Determine position category:
   - BOTH_LEFT: both cards in positions 1-3
   - BOTH_RIGHT: both cards in positions 4-6
   - SPLIT: one card in 1-3 and one in 4-6
3. Apply corresponding rearrangement based on classification
