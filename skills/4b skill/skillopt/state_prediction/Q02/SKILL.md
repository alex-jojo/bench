

## Rule: Key-based Rearrangement

**Condition**: Before each press, identify both cards of the color assigned to the chosen key.

**Decision**: 
- If both cards are in positions 1-3 (left half): Keep them in left half
- If both cards are in positions 4-6 (right half): Keep them in right half
- If one card is in each half (split): Swap them between halves

**Effect**: The queue is rearranged according to the identified rule, with cards staying in their half or swapping in split cases. Other cards remain unchanged.

## Rule: Action Consistency

**Condition**: The same key and case must use the same rearrangement rule.

**Decision**: 
- If the same key is used across steps, the rearrangement rule must remain consistent.
- If the rule changes between steps, the action is invalid.

**Effect**: The action is rejected if the rearrangement rule differs for the same key across steps.

When using key K1 (B), K2 (G), K3 (R): when both cards are in left half (positions 1-3), rearrange to left; when both in right half (4-6), rearrange to right; split cases swap positions.

For key K1 (B), K2 (G), K3 (R): if both cards in left, move to left. If both in right, move to right. SPLIT: swap. Same for K2 (G) and K3 (R).
