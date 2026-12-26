# Complete skill directory

## File SKILL.md

---
name: q06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Rearrangement Rules

Each key has deterministic behavior based on the spatial relationship of its inspected color's cards:

- **K1 (G):**
  - **BOTH_LEFT**: Swap the two G cards within positions 1-3 (e.g., positions 2 ↔ 3).
  - **BOTH_RIGHT**: Swap the two G cards within positions 4-6 (e.g., positions 5 ↔ 6).
  - **SPLIT**: Swap the G cards across the queue halves (e.g., position 2 ↔ 5, 3 ↔ 4).

- **K2 (B):**
  - **BOTH_LEFT**: Move both B cards to positions 4-5.
  - **BOTH_RIGHT**: Move both B cards to positions 1-2.
  - **SPLIT**: Move the left B card to position 6 and the right B card to position 1.

- **K3 (R):**
  - **BOTH_LEFT**: Move both R cards to positions 4-5.
  - **BOTH_RIGHT**: Swap the two R cards within positions 4-6 (e.g., positions 5 ↔ 6).
  - **SPLIT**: Swap the R cards across the queue halves (e.g., position 3 ↔ 6).

Only the inspected color's cards should be rearranged. Apply the same rule for the same key-case pairing. When handling SPLIT configurations, swap positions across halves (e.g., 2 ↔ 5, 3 ↔ 4) and avoid shifting within halves. After each action, verify if the current state matches the target's first 3-4 elements; if so, prioritize completing remaining steps rather than repeating actions.

### Preservation and Pre-Action Checks

- **Preservation Rules**: When applying BOTH_LEFT or BOTH_RIGHT rules, preserve the positions of the two inspected color cards. Rearrange only non-inspected cards within their half.
- **Pre-Action Verification**: Before applying any rule, verify the exact positions of the two target cards (using the inspection_colors map) to ensure correct rule application.
- **Position-Dependent Effects**: Determine if the inspected color's cards are SPLIT (one in each half), BOTH_LEFT (both in 1-3), or BOTH_RIGHT (both in 4-6). The rearrangement rule depends on this configuration.
- **Split-State Handling**: When a color's cards are split, pressing its key swaps their positions across the queue (e.g., K1 moves split G cards to positions 1 and 6). This is critical for final alignment.
- **Iterative Refinement**: Repeated key presses with the same configuration may incrementally adjust card positions toward the goal. Track intermediate states to ensure progress.

For detailed examples of key-case behavior, see [references/transition-rules.md](references/transition-rules.md).


## File references/transition-rules.md

---
name: transition-rules-examples
description: Detailed examples of key-case behavior
---

## Key-Case Transition Rules

### K1 (G)
| Case     | Action                          | Example Transition               |
|----------|----------------------------------|----------------------------------|
| BOTH_LEFT | Swap G cards in positions 1-3   | G88 (pos 1) ↔ G95 (pos 2) → G95 (pos 1), G88 (pos 2) |
| SPLIT    | Swap G cards across halves      | G88 (pos 3) ↔ G95 (pos 5) → G88 (pos 5), G95 (pos 3) |
| BOTH_RIGHT | Swap G cards in positions 4-6 | G88 (pos 5) ↔ G95 (pos 6) → G95 (pos 5), G88 (pos 6) |

### K2 (B)
| Case     | Action                          | Example Transition               |
|----------|----------------------------------|----------------------------------|
| BOTH_LEFT | Move B cards to positions 4-5   | B12 (pos 1), B34 (pos 2) → B12 (pos 4), B34 (pos 5) |
| SPLIT    | Move left B to pos 6, right B to pos 1 | B12 (pos 2), B34 (pos 5) → B12 (pos 6), B34 (pos 1) |
| BOTH_RIGHT | Swap B cards in positions 4-6 | B12 (pos 4) ↔ B34 (pos 6) → B34 (pos 4), B12 (pos 6) |

### K3 (R)
| Case     | Action                          | Example Transition               |
|----------|----------------------------------|----------------------------------|
| BOTH_LEFT | Move R cards to positions 4-5   | R56 (pos 1), R78 (pos 2) → R56 (pos 4), R78 (pos 5) |
| SPLIT    | Swap R cards across halves      | R56 (pos 3), R78 (pos 5) → R56 (pos 5), R78 (pos 3) |
| BOTH_RIGHT | Swap R cards in positions 4-6 | R56 (pos 5) ↔ R78 (pos 6) → R78 (pos 5), R56 (pos 6) |

