# Complete skill directory

## File SKILL.md

---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Rearrangement Rules

Each key has distinct rules for different branch types. Apply rules only after confirming the branch type via explicit position verification:

- **K1 (G)**:
  - **BOTH_LEFT**: Swap positions of both green cards within positions 1-3 (e.g., positions 2 and 3 → swap to 3 and 2). Maintain relative order of non-G cards.
  - **BOTH_RIGHT**: Swap positions of both green cards within positions 4-6. Maintain relative order of non-G cards.
  - **SPLIT**: Move left green card to position 1, right green card to position 3. Leave other cards unchanged.

- **K2 (R)**:
  - **BOTH_LEFT**: Swap positions of both red cards within positions 1-3. Maintain non-R card order.
  - **BOTH_RIGHT**: Swap positions of both red cards within positions 4-6. Maintain non-R card order.
  - **SPLIT**: Move front red card to position 1 and back red card to position 6. Leave other cards unchanged.

- **K3 (B)**:
  - **BOTH_LEFT**: Swap positions of both blue cards within positions 1-3. Maintain non-B card order.
  - **BOTH_RIGHT**: Swap positions of both blue cards within positions 4-6. Maintain non-B card order.
  - **SPLIT**: Move left blue card to position 1 and right blue card to position 3. Leave other cards unchanged.

### Critical Validation Protocol
1. **Branch Verification**: Before applying rules, explicitly confirm card positions:
   - Count positions 1-3 as LEFT, 4-6 as RIGHT
   - Confirm both target color cards are in LEFT, RIGHT, or split (one in each half)
2. **Position Tracking**: After applying rules, verify that:
   - Target color cards are in expected positions
   - Non-target cards remain in original relative order unless explicitly shifted by the rule
3. **Consistency Constraint**: The same key/branch combination always applies the same rearrangement rule. Do not assume exceptions based on card order or position numbers.

### Key-Branch Rule Consistency
- The same key and branch (e.g., K1/SPLIT) must apply the **exact same rearrangement rule** in every state. Conflicting swaps for the same key/branch (as seen in steps 3-4 of H14) invalidate transitions and prevent goal completion.

### Branch Type Determination
- Branch classification depends **strictly on card positions**:
  - BOTH_LEFT: both inspected color cards in positions 1-3
  - BOTH_RIGHT: both in 4-6
  - SPLIT: one in each half
- Example: In H14 step 2, K2's R cards were in positions 2-3 (BOTH_LEFT), but the agent incorrectly triggered a cross-half swap, violating this rule.

### Rule Table Reference
- For precise action outcomes, consult the detailed transition rules in [references/transition-rules.md](references/transition-rules.md). This file specifies exact position mappings for each key (K1/K2/K3) and branch (SPLIT/BOTH_LEFT/BOTH_RIGHT). Always verify that the same key+branch combination produces identical card movements across all instances.

## Key Selection Prioritization

- **Always use K3** when manipulating B cards (inspection_colors: B). K3 is the only key that can move B cards to the front when they are split.
- **Avoid K2** when B cards are the target. K2's SPLIT rule moves B cards to the end of the queue (observed in step 2 of H11).
- **Avoid K1** when B cards need to be moved to the front. K1's SPLIT rule swaps positions 1 and 4, which does not advance B cards forward (observed in steps 1 and 5 of H11).


## File references/transition-rules.md

# Transition Rules Table

This document defines exact card position mappings for each key-branch combination. Example format:

## K1: Green
- BOTH_LEFT: [1,2,3,4,5,6] → [2,1,3,4,5,6]
- SPLIT: [1,2,3,4,5,6] → [4,2,3,1,5,6]
- BOTH_RIGHT: [1,2,3,4,5,6] → [1,2,3,5,4,6]

## K2: Red
- BOTH_LEFT: [1,2,3,4,5,6] → [2,1,3,4,5,6]
- SPLIT: [1,2,3,4,5,6] → [4,2,3,1,5,6]
- BOTH_RIGHT: [1,2,3,4,5,6] → [1,2,3,5,4,6]

## K3: Blue
- BOTH_LEFT: [1,2,3,4,5,6] → [2,1,3,4,5,6]
- SPLIT: [1,2,3,4,5,6] → [4,2,3,1,5,6]
- BOTH_RIGHT: [1,2,3,4,5,6] → [1,2,3,5,4,6]

