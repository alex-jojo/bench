# Complete skill directory

## File SKILL.md

---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color Assignment Verification
1. Confirm action color matches key (K1=G, K2=R, K3=B)
2. Identify case: BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (cross-half)
3. Apply rearrangement: BOTH_RIGHT→left half, BOTH_LEFT→right half, SPLIT→swap positions
4. Only manipulate target color cards; ignore others

### Both-Right Rearrangement
Move leftmost card to front while maintaining relative order between the two cards.

### Split Position Rules
- **K2 (R)**: Move one card to left half (1-3), one to right half (4-6)
- **K3 (B)**: Move right-half card to left half
- **K1 (G)**: Assume BOTH_LEFT/BOTH_RIGHT based on initial state

### Key Consistency
Use same key for color across all cases (BOTH_LEFT/SPLIT/BOTH_RIGHT). Prioritize inspection order: G (K1) → R (K2) → B (K3)

### Iterative Adjustments
For splits, alternate keys (K1→K2→K3) to gradually align cards. Reapply keys to refine positions within target halves. Example: Use K3 (B) to align B30/B73 into left/right halves.

### Budget Prioritization
Always prioritize actions that directly address target card positions first. For example, position R63 before other cards if it's a critical step.

For detailed rules, see [transition-rules.md](references/transition-rules.md) and [split-position-rules.md](references/split-position-rules.md)


## File references/split-position-rules.md

## Split Position Rules
- **K2 (R)**: When split (positions 3 and 5), move one to left half (1-3), one to right half (4-6)
- **K3 (B)**: When split, move right-half card (4-6) to left half (1-3)
- **K1 (G)**: Split positions are undefined; assume BOTH_LEFT/BOTH_RIGHT based on initial state

## File references/transition-rules.md

## Key Transition Rules

### K1 (Green)
- **Both-Left**: No action (cards already in left half)
- **Both-Right**: Move both cards to left half
- **Split**: Move both cards to right half

### K2 (Red)
- **Both-Left**: Move both cards to right half
- **Both-Right**: No action (cards already in right half)
- **Split**: Move both cards to left half

### K3 (Blue)
- **Both-Left**: Move both cards to right half
- **Both-Right**: Move both cards to left half
- **Split**: Move both cards to right half

### Validation
- Confirm card IDs remain unchanged
- Verify positions match specified pattern
- Check if target state is achieved

