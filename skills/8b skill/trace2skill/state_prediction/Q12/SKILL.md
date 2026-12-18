# Complete skill directory

## File SKILL.md

---
name: q12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Position Analysis
1. Identify distribution: BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (cross-half)
2. Use inspection colors (K1: B, K2: G, K3: R) to target cards
3. Apply half-specific rules: align split cards across halves, cluster both-left/right cards

### Key-Specific Rearrangement
- **K1 (B)**: BOTH_LEFT → swap to 4-5; SPLIT → swap 3↔4
- **K2 (G)**: BOTH_LEFT → move to 4-6; SPLIT → prioritize left card to middle third (position 3)
- **K3 (R)**: SPLIT → right card to position 5; BOTH_RIGHT → swap 6↔1

### Split Handling
1. Prioritize left card to middle third (position 3) first
2. Cross-half swaps (e.g., 2↔5) for alignment
3. K3/R: right card to position 5; K2/G: left card to position 4

### Iterative Workflow
1. Analyze initial distribution (BOTH/SPLIT)
2. Apply color-specific rules in order: K1 (B) → K3 (R) → K2 (G)
3. Verify positional changes after each action
4. Prioritize moves reducing distance to goal state

### Validation
- Confirm card positions before acting
- Document states for failure analysis
- Ensure consistent rules per key/case pair

For examples, see [references/transition-rules.md](references/transition-rules.md)

For examples, see [references/transition-rules.md](references/transition-rules.md)


## File references/transition-rules.md

## Transition Rule Examples
### K3 Split Red Swap
Red cards in 3/5 → swap to 4/3 via K3 press
### K2 Both-Left Green Move
Green in 1-2 → move to 4-6 when K2 is pressed
### Consistency Check
Always apply same rearrangement pattern for key/case pairs
### High-Impact Prioritization
Resolve splits first (e.g., K1/B repositioning from right to left half)

