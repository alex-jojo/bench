# Complete skill directory

## File SKILL.md

---
name: q12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Associations
Each key inspects a specific color:
- K1: Blue (B)
- K2: Green (G)
- K3: Red (R)

### Branch-Specific Rules
When applying a key's action, only the inspected color's cards are affected. Follow these patterns:

**SPLIT Case**: Swap the positions of the two inspected color cards directly, regardless of adjacency. Example: For K3 (R) with cards in positions 3 and 5, swap positions 3 ↔ 5.

**BOTH_LEFT Case**: Swap the inspected color cards within positions 1-3. Example: For K2 (G) with cards in positions 1 and 2, swap positions 1 ↔ 2.

**BOTH_RIGHT Case**: Swap the inspected color cards within positions 4-6. Example: For K1 (B) with cards in positions 4 and 6, swap positions 4 ↔ 6.

### Key-Specific Rearrangement Rules
Apply these precise rules based on the key and branch condition:

- **K1 (B) - BOTH_LEFT**: Swap positions 2 ↔ 4 (maintaining relative order within left half)
- **K1 (B) - SPLIT**: Move left B card to position 2, right B card to position 5
- **K1 (B) - BOTH_RIGHT**: Swap positions 4 ↔ 6 (maintaining relative order within right half)

- **K2 (G) - BOTH_LEFT**: Swap positions 1 ↔ 3 (maintaining relative order within left half)
- **K2 (G) - SPLIT**: Swap positions 3 ↔ 6 (when G cards are split between positions 2 and 5)
- **K2 (G) - BOTH_RIGHT**: Swap positions 4 ↔ 6 (maintaining relative order within right half)

- **K3 (R) - SPLIT**: Swap positions 2 ↔ 5 (when R cards are split between positions 1 and 6)
- **K3 (R) - BOTH_LEFT**: Swap positions 2 ↔ 3 (maintaining relative order within left half)
- **K3 (R) - BOTH_RIGHT**: Swap positions 4 ↔ 5 (maintaining relative order within right half)

**Critical Constraint**: Actions must only manipulate the inspected color's cards. Moving unrelated cards (e.g., B during K2 actions) is a fatal error.

## Goal Verification
After each action, explicitly check if the current state matches the recorded target state. If it does, terminate the attempt immediately to maximize reward and avoid wasting budget.

### Strategic Action Prioritization
Always prioritize actions that directly address goal requirements (e.g., positioning B79 front, aligning G8/B87). Valid transitions alone are insufficient if they don't progress toward the target state.

### Validation Checkpoints
1. Verify card positions match rule outcomes
2. Confirm no unintended displacement of critical cards (e.g., B26)
3. Cross-reference with [transition-rule-evidence.md](references/transition-rule-evidence.md) for edge cases


## File references/transition-rule-evidence.md

# Transition Rule Evidence

**K1/BOTH_LEFT Example**: [B42, B53, X, X, X, X] → [B53, B42, X, X, X, X] (swap 1↔2)
**K2/BOTH_RIGHT Example**: [X, X, X, G81, G52, X] → [X, X, X, G52, G81, X] (swap 4↔5)
**K3/SPLIT Example**: [X, R58, X, X, R19, X] → [X, X, R58, R19, X, X] (move left to 3, right to 4)

**K1/SPLIT Example**: [G4, B61, ...] → [B59, G4, ...] (move B to front)
**K2/SPLIT Example**: [B80, G74, R62, B33, R20, G80] → [B80, G74, G80, B33, R20, R62] (swap 3↔6)
**K3/BOTH_LEFT Example**: [R64, R47, B24, B83, G13, G42] → [B24, R64, R47, B83, G13, G42] (shift R cards right)

Additional edge cases and detailed examples here.

