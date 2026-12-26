---
name: q12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color Position Verification
Before applying any rule, confirm whether the color cards are in BOTH_LEFT (positions 1-3), BOTH_RIGHT (positions 4-6), or SPLIT (one in each half). This determines the exact rearrangement pattern.

### Inspected Color Verification
Before any swap: Confirm both inspected color cards' positions (using inspection_colors). For the chosen key:
1. If BOTH_LEFT: Only rearrange cards in 1-3
2. If BOTH_RIGHT: Only rearrange cards in 4-6
3. If SPLIT: Swap the two cards directly

**Critical**: Never swap non-inspected color cards. All actions must involve the inspected color's cards to avoid wasting actions.

### Key-specific Rearrangement Rules
- **K1 (B)**: 
  - BOTH_LEFT: Swap positions 2↔3
  - SPLIT: Move left B to right half (position 5 or 6), keep right B in original position
  - BOTH_RIGHT: Prioritize moving cards to positions 3 and 4
- **K2 (G)**: 
  - BOTH_LEFT: Swap positions 1↔2
  - SPLIT: Move right G to position 3
  - BOTH_RIGHT: Move left G to front
- **K3 (R)**: 
  - BOTH_LEFT: Swap positions 1↔2
  - SPLIT: Move right R to end (position 6)
  - BOTH_RIGHT: Swap first and last elements

### Rule Consistency
Each key uses the same rearrangement rule across all cases. Identify the rule once and apply it consistently for the same key.

### Action Verification
Before pressing:
1. Confirm cards are in BOTH_LEFT/BOTH_RIGHT (apply opposite-half shift) or SPLIT (apply separation)
2. Verify action will alter queue; skip if no change occurs
3. For K3, ensure moved cards align with target position requirements

### No-Op Prevention
Before executing any press, confirm that the action alters the queue. Avoid pressing keys when the current state already matches the target configuration.
