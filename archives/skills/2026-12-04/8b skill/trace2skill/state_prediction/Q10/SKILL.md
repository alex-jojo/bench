# Complete skill directory

## File SKILL.md

---
name: q10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Transition Rules
1. **BOTH_LEFT**: Swap cards within positions 1-3 (e.g., B59 in 2 ↔ B78 in 3). Prioritize aligning with target positions 1-2.
2. **BOTH_RIGHT**: Swap cards within 4-6 (e.g., B59 in 5 ↔ B78 in 6). Move left card (position 4) to front (1) while keeping right card (6) in place.
3. **SPLIT**: Swap left card (position 2) with 3 (left half), right card (position 6) with 5 (right half). Example: G2 (2) ↔ G5 (6) → G2 (3), G5 (5).

### Key-Specific Behavior
- **K1 (G)**: Prioritize BOTH_RIGHT to move G cards right; if SPLIT, swap to align with target.
- **K2 (B)**: Use SPLIT to iteratively shift B cards; if BOTH_LEFT, swap to left half.
- **K3 (R)**: Target BOTH_LEFT to align R cards left; if SPLIT, swap to refine positions.

### Color Prioritization
Process in inspection order (K1 → K2 → K3) to maintain G-R-B sequence. Avoid redundant swaps: do not press same key if cards are already in pre-swap positions (e.g., positions 3 & 4 for R). Resolve splits first by shifting cards between halves.

### Iterative Adjustments
Apply same key repeatedly for incremental corrections. Verify post-action positions match expected cases. If no change occurs, retry with different key or strategy.

### Position Tracking
1. Identify both cards' positions
2. Classify as BOTH_LEFT/BOTH_RIGHT/SPLIT
3. Apply pre-defined rearrangement logic
4. Confirm state changes after each action


## New Section

## Reference: Transition Rule Evidence
See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed case studies of successful transitions.

## File references/transition-rule-evidence.md

## Transition Rule Evidence

### BOTH_LEFT Case
- Swap cards within positions 1-3 (e.g., B59 in 2 ↔ B78 in 3) to maintain front-half order.

### BOTH_RIGHT Case
- Swap cards within 4-6 (e.g., B59 in 5 ↔ B78 in 6). Move left card (position 4) to front (1) while keeping right card (6) in place.

### SPLIT Case
- Swap left card (position 2) with 3 (left half), right card (position 6) with 5 (right half). Example: G2 (2) ↔ G5 (6) → G2 (3), G5 (5).

### Key-Specific Examples
- **K1 (G)**: Pressing on SPLIT cards (e.g., G2 in 1, G5 in 6) swaps to align with target positions.
- **K2 (B)**: Pressing on BOTH_LEFT cards (e.g., B59 in 1, B78 in 2) swaps to left half.
- **K3 (R)**: Pressing on BOTH_RIGHT cards (e.g., R41 in 6, R42 in 5) swaps to refine positions.

### Color Order Criticality
Disrupting G-R-B sequence (e.g., placing B cards first) invalidates the target. Move G cards to front positions 1-3 first, then R cards to 4-6, and finally B cards to remaining slots.

