# Complete skill directory

## File SKILL.md

---
name: q09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Branch Determination Protocol
1. Before any action, **explicitly verify** the positions of both cards for the key's color:
   - BOTH_LEFT: positions 1-3
   - BOTH_RIGHT: positions 4-6
   - SPLIT: one card in 1-3, one in 4-6
2. Use this classification to **select the exact rearrangement rule** from the transition table (see reference).

### Validation Checkpoints

Before applying a rule:
1. Verify the card positions match the branch condition (BOTH_LEFT, BOTH_RIGHT, SPLIT)
2. Confirm only the inspected color's cards are rearranged
3. Ensure non-target cards retain their original order and positions

### Key-Specific Rearrangement Rules

- **K1 (Red):**
  - *BOTH_LEFT*: Swap positions 3 and 6 (observed in H12 step 1 and H19 step 2).
  - *BOTH_RIGHT*: Move R cards to positions 3 and 5. Swap the leftmost non-R card (e.g., G94) to position 6 (from H14).
  - *SPLIT*: Move the first G card to position 1 and reposition R cards to positions 4/5 (from H18).

- **K2 (Blue):**
  - *SPLIT*: Move the right blue card to position 6 (e.g., B8 moves to 6, others shift left).
  - *BOTH_RIGHT*: Rotate first three positions left by one (observed in H19 step 1).

- **K3 (Green):**
  - *BOTH_LEFT*: Swap G cards in positions 1-2 with B cards in positions 1-5 (from H12 step 4).
  - *SPLIT*: Swap the right G card (position 5) with position 6's B card (from H12 step 2).
  - *BOTH_RIGHT*: Swap positions 2 and 4 (e.g., R49 ↔ G44) (from H18).

### Reference
For detailed transition rules per key/branch and validation evidence, see [references/transition-rules.md](references/transition-rules.md).


## File references/transition-rules.md

---
name: transition-rules
description: Key-specific rearrangement patterns and validation evidence
---

# Transition Rules by Key and Branch

## K1 (Red)
| Branch     | Rearrangement Pattern                          | Example Transition                     | Evidence |
|------------|------------------------------------------------|----------------------------------------|----------|
| BOTH_LEFT  | Swap positions 3 ↔ 6                           | [B78, R49, R85, G44, G21, B17] → [B78, R49, B17, G44, G21, R85] | H12, H19 |
| BOTH_RIGHT | Move R cards to 3/5; swap leftmost non-R to 6 | [B78, G94, R49, G21, R85, G44] → [B78, G94, R85, G21, R49, G44] | H14      |
| SPLIT      | Move first G to 1; reposition R to 4/5        | [B78, B17, R49, G21, R85, G44] → [G21, B78, B17, R49, R85, G44] | H18      |

## K2 (Blue)
| Branch     | Rearrangement Pattern                          | Example Transition                     | Evidence |
|------------|------------------------------------------------|----------------------------------------|----------|
| SPLIT      | Move right B to 6                              | [B78, B17, G44, G21, R85, R49] → [B78, G44, B17, G21, R85, R49] | H12      |
| BOTH_RIGHT | Rotate first three positions left by one       | [B78, R49, B17, G44, G21, R85] → [R49, B17, G44, B78, G21, R85] | H19      |

## K3 (Green)
| Branch     | Rearrangement Pattern                          | Example Transition                     | Evidence |
|------------|------------------------------------------------|----------------------------------------|----------|
| BOTH_LEFT  | Swap G cards in 1-2 with B cards in 1-5        | [B78, G44, B17, G21, R85, R49] → [B78, B17, G44, G21, R85, R49] | H12      |
| SPLIT      | Swap right G (pos 5) with pos 6's B card       | [B78, B17, G44, G21, R85, R49] → [B78, B17, G44, G21, R49, R85] | H12      |
| BOTH_RIGHT | Swap positions 2 ↔ 4                           | [B78, R49, B17, G44, G21, R85] → [B78, G44, B17, R49, G21, R85] | H18      |

