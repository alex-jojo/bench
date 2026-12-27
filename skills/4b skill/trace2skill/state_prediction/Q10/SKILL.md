# Complete skill directory

## File SKILL.md

---
name: q10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Branch Determination
1. For each key (K1: G, K2: B, K3: R), identify both cards of their color
2. Check positions:
   - BOTH_LEFT if both in 1-3
   - BOTH_RIGHT if both in 4-6
   - SPLIT if one in each half
3. Apply swap rule based on branch type (see Split Swap Logic below)

### Split Swap Logic
When branch is SPLIT:
- Swap cards across halves (positions 1-3 with 4-6)
- Maintain card identities but exchange positions
- Do NOT move cards to arbitrary positions

### Movement Constraints
- BOTH_LEFT: Keep cards within 1-3; do not move out of left half
- BOTH_RIGHT: Keep cards within 4-6; do not move out of right half
- SPLIT: Swap symmetrically (e.g., 1→6, 2→5, 3→4)

### Verification Checklist
1. Confirm card positions before branch selection
2. Apply swap rules strictly for SPLIT
3. Validate resulting state against recorded transitions

### Key-Color Association and Specific Rules
- **K1 (G) in SPLIT**: Swap G cards between halves (e.g., positions 2/5 or 3/6)
- **K2 (B) in SPLIT**: Swap B cards between halves (e.g., positions 3/4 or 5/6)
- **K3 (R) in BOTH_LEFT**: Swap R cards within positions 1-3 (e.g., positions 1/3)
- **K3 (R) in BOTH_RIGHT**: Swap R cards within positions 4-6 (e.g., positions 4/6)

### Action Validation
- After applying the rule, verify the after-state matches the expected outcome. If unchanged, discard the action.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### Branch Determination
- BOTH_LEFT: Both cards in positions 1-3
- BOTH_RIGHT: Both cards in positions 4-6
- SPLIT: One card in each half

### SPLIT Swap Rules
- Swap positions symmetrically: 1→6, 2→5, 3→4
- Maintain card identity during swaps

### Verification Checklist
1. Confirm card positions before branch selection
2. Apply swap rules strictly for SPLIT
3. Validate resulting state against recorded transitions

