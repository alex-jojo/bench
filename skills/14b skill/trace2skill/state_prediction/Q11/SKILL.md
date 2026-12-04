# Complete skill directory

## File SKILL.md

---
name: q11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Rearrangement Rules

Each key applies fixed rules to its inspected color's cards:

- **K1 (Red)**
  - **BOTH_LEFT**: Swap the two R cards within positions 1-3 (e.g., pos1 ↔ pos2 or pos2 ↔ pos3).
  - **BOTH_RIGHT**: Swap the two R cards within positions 4-6 (e.g., pos4 ↔ pos5 or pos5 ↔ pos6).
  - **SPLIT**: Swap the left R card (pos1-3) with the right R card (pos4-6) across halves.

- **K2 (Green)**
  - **BOTH_LEFT**: Swap the two G cards within positions 1-3.
  - **BOTH_RIGHT**: Swap the two G cards within positions 4-6.
  - **SPLIT**: Swap the left G card (pos1-3) with the right G card (pos4-6) across halves.

- **K3 (Blue)**
  - **BOTH_LEFT**: Swap the two B cards within positions 1-3.
  - **BOTH_RIGHT**: Swap the two B cards within positions 4-6.
  - **SPLIT**: Swap the left B card (pos1-3) with the right B card (pos4-6) across halves.

**Critical Constraint**: Only the two inspected-color cards may move. All other cards remain unchanged.

### Validation Checkpoints
1. Confirm that split cases only swap the two inspected-color cards across halves (e.g., K1 swaps R cards between left/right halves).
2. Ensure BOTH_LEFT/BOTH_RIGHT cases only involve swapping the two inspected-color cards within their respective halves.
3. Verify that no non-inspected-color cards are moved during transitions.
4. After each action, cross-check the observed queue rearrangement against the rule for that configuration.
5. If the result matches the recorded after-state, confirm the transition; otherwise, note unresolved effects.

### Target Position Constraints
- **R26 must be in position 1** for goal completion.
- **R44 must be in position 6** for goal completion.
- Always verify these positions after each action.

### Strategic Action Guidelines
- **Sequential Key Order**: Use K3 → K1 → K2 to systematically resolve blue → red → green cards, minimizing conflicts.
- **Iterative Key Pressing**: Repeatedly pressing the same key on SPLIT cases can progressively align target colors toward goal positions.
- **Cluster Resolution**: For left-clustered configurations, pressing the key moves cards to split positions while shifting others. For right-clustered, swaps with left-half cards.
- **Targeted Key Selection**: Always select the key matching the split pair's color to enable direct manipulation (e.g., pressing K1 for split red cards).

For detailed examples of valid and invalid transitions, see [transition-rule-evidence.md](references/transition-rule-evidence.md). This reference provides concrete cases to validate rule application.


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Evidence-based examples of key-case transitions
---

## Observed Valid Transitions

### K1 (Red) - SPLIT
**Before**: [G56, R24, G85, R93, B54, B90]  
**After**: [G56, R93, G85, R24, B54, B90]  
**Action**: Swap R24 (pos2) ↔ R93 (pos4) across halves.

### K2 (Green) - BOTH_LEFT
**Before**: [G56, G24, R93, B54, B90, R85]  
**After**: [G24, G56, R93, B54, B90, R85]  
**Action**: Swap G56 (pos1) ↔ G24 (pos2) within left half.

### K3 (Blue) - BOTH_RIGHT
**Before**: [G56, R24, B93, G85, B54, B90]  
**After**: [G56, R24, B54, G85, B93, B90]  
**Action**: Swap B93 (pos3) ↔ B54 (pos5) within right half.

## Invalid Transitions (To Avoid)
- K1 (Red) - SPLIT: Do not swap R with non-R cards (e.g., B54 in H10 error).

