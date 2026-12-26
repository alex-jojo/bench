# Complete skill directory

## File SKILL.md

---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Card Position Analysis Before Action
Before pressing a key, determine the positions of both inspected color cards:
- **BOTH_LEFT**: Cards in positions 1-3
- **BOTH_RIGHT**: Cards in positions 4-6
- **SPLIT**: One card in 1-3, one in 4-6

Apply the corresponding key-specific rule based on this classification. For SPLIT cases, use the observed swap pattern (e.g., K2 swaps positions 3↔5 for blue).

### Key-Specific Rearrangement Rules

Apply these deterministic rules for each key and configuration:

- **K1 (Red)**
  - **SPLIT**: Move left red to position 1, right red to position 3
  - **BOTH_LEFT**: Swap red cards between positions 1 and 2
  - **BOTH_RIGHT**: Swap red cards between positions 5 and 6

- **K2 (Blue)**
  - **SPLIT**: Swap blue cards between positions 3 and 5
  - **BOTH_LEFT**: Move left blue to position 1, right blue to position 6
  - **BOTH_RIGHT**: Move right blue to position 4, left blue to position 5

- **K3 (Green)**
  - **BOTH_LEFT**: Move first green to position 1, second green to position 6
  - **SPLIT**: Move left green to position 2, right green to position 4
  - **BOTH_RIGHT**: Swap green cards between positions 5 and 6

### Example: K2 (Blue) BOTH_LEFT
Example: [B89, Bxx, Gxx] → [B89, Gxx, Bxx] (move Bxx to position 6 and swap with position 3).

### Validation Checkpoints
Before executing any action:
1. Identify the key's inspected color and locate both cards
2. Determine if cards are SPLIT, BOTH_LEFT, or BOTH_RIGHT
3. Apply the corresponding swap rule strictly
4. Verify post-action state maintains second-half cards in second half during SPLIT cases

### Post-Action Verification
After applying a rule, explicitly compare the resulting state to the target state. If the state does not match the target, note discrepancies and consider additional actions. If the state matches the target exactly, terminate immediately without further actions.

### Prioritization of Misplaced Colors
Address colors that are out of their target positions first. Resolve SPLIT cases before handling cards in the same half. This sequential approach minimizes redundant actions and aligns with goal-state progression.

### Goal Alignment Priority
- **Prioritize First Goal Card**: Intermediate steps must explicitly move the first element of the target state to the front. For example, if B3 is the first goal card, take immediate actions (e.g., pressing K2) to move it leftward until it reaches position 1.

For detailed rule validation, see [references/transition-rule-evidence.md](references/transition-rule-evidence.md).


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Detailed validation of key-case rearrangement rules
---

## Key-Case Rule Evidence

### K3 (G) SPLIT Inconsistency (H18)
**Step 1**: G37 (pos3) + G8 (pos5) → swapped with R28 (pos6)
**Step 5**: G37 (pos2) + G8 (pos4) → swapped with R66 (pos5)
**Rule**: When G cards are split, swap the rightmost G card with position 6.

### K2 (B) BOTH_LEFT Misapplication (H18)
**Step 3**: B89 (pos1) + Bxx (pos2) → B89 moved to pos6, G37 moved to pos2
**Rule**: When both B cards are in positions 1-3, move the second B card (pos2) to pos6 and swap with pos3 (non-B).

