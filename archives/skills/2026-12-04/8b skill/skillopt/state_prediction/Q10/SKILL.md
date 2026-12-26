

## Position State Detection
1. For selected key's color, scan queue to find both cards
2. If both cards are in positions 1-3 → mark as BOTH_LEFT
3. If both cards are in positions 4-6 → mark as BOTH_RIGHT
4. If cards are split between halves → mark as SPLIT
5. Before applying a key, explicitly verify both card positions to ensure accurate state classification

## Key Selection Strategy
1. Prioritize keys whose color has both cards in the same half (BOTH_LEFT/BOTH_RIGHT)
2. Use SPLIT keys only when no other options exist
3. Prioritize keys that resolve the most critical mismatches in the current state
4. Avoid repeating keys without observing positional changes

## Rearrangement Execution
1. For BOTH_LEFT: move both cards to positions 4-6
2. For BOTH_RIGHT: move both cards to positions 1-3
3. For SPLIT: swap positions to group cards together
4. Prioritize keys that address the most misaligned cards in the current state
5. Always verify card positions after each action

## Key Order Optimization
1. Start with keys that handle color pairs closest to their target positions
2. Use keys that can resolve multiple misalignments per press
3. Monitor progress toward the goal configuration after each press
4. Track remaining budget and avoid redundant operations
