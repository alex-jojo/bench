# Complete skill directory

## File SKILL.md

---
name: q02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Specific Action Targeting
Each key press must exclusively affect the two cards of the assigned color:
- K1 (B): Only blue cards (B54, B5)
- K2 (G): Only green cards (G79, G68)
- K3 (R): Only red cards (R18, R44)

### Branch Classification Validation
Determine the branch by checking the positions of both cards of the inspected color:
- BOTH_LEFT: both cards in positions 1-3
- BOTH_RIGHT: both cards in positions 4-6
- SPLIT: one card in 1-3 and the other in 4-6

Misclassifying this leads to invalid actions. For instance, in H08 step 1, G cards at positions 2 and 4 must trigger SPLIT, not BOTH_LEFT.

### Key-Branch Rule Verification
Before executing an action, explicitly verify the rule for the selected key and branch using the inspection_colors map. For example, when pressing K2 (G), confirm whether the G cards are BOTH_LEFT, BOTH_RIGHT, or SPLIT. Refer to the rule table provided in the task description for the exact rearrangement pattern associated with each key-branch combination.

### Validation Checklist
1. Verify the action's inspected color matches the key's assigned color (inspection_colors map)
2. Confirm branch classification uses only the inspected color's card positions
3. Ensure the rearrangement rule operates exclusively on the inspected color's cards
4. Check that no non-target color cards are modified
5. After each action, update positions dynamically to avoid stale state errors (e.g., K3 SPLIT in step 2 failed because R30 had already moved to pos6).

### Color-Specific Rearrangement Constraints
When applying a rule, only rearrange cards of the inspected color. For example, K2 (G) operations must only affect G cards, and K3 (R) operations must only affect R cards. The H08 step 2 error involved swapping non-R cards during a K3 (R) action, which violates this constraint.

For detailed rule examples and edge cases, see: [Transition Rule Evidence](references/transition-rule-evidence.md), [Branch Execution Examples](references/transition-branch-examples.md), [K1 Rules](references/transition-rule-k1.md), [K2 Rules](references/transition-rule-k2.md), [K3 Rules](references/transition-rule-k3.md).

## Key-Specific Rearrangement Rules

Each key has distinct rules for branches:

- **K1 (Blue)**:
  - **SPLIT**: Swap the two B cards across halves (e.g., B@pos2 ↔ B@pos5 if split between 1-3 and 4-6). Example: [G37, B12, G7, B21, R16] → [G37, B12, G7, B21, R16] (no change if B cards are already split). See [Transition Rule Evidence](references/transition-rule-evidence.md).
  - **BOTH_LEFT**: Swap positions 2 ↔ 5 (e.g., [B54, G79, R18, B5, ...] → [B5, G79, R18, B54, ...]).
  - **BOTH_RIGHT**: Swap positions 4 ↔ 3 and 6 ↔ 5 (e.g., [G37, G7, R83, B12, B21, R16] → [G37, G7, B12, B21, R16, R83]).

- **K2 (Green)**:
  - **BOTH_LEFT**: Swap positions 1 ↔ 4 and 2 ↔ 5 (e.g., [G37, G7, B12, B21, R16] → [B12, B21, G37, G7, R16]).
  - **SPLIT**: Swap positions 3 ↔ 6 (e.g., [G37, G7, B12, B21, R16] → [G37, G7, R16, B21, B12]). If split across 1-3 and 4-6, move right G to 1 and left G to 6 (e.g., [G7, B12, B21, G37] → [G37, B12, B21, G7]).
  - **BOTH_RIGHT**: Move front G to 1 and rear G to 5 (e.g., [B5, R18, B54, G68, ...] → [G68, B5, R18, B54, ...]).

- **K3 (Red)**:
  - **BOTH_LEFT**: Left-rotate positions 1-3 (e.g., [R84, G64, R30] → [R30, R84, G64]).
  - **SPLIT**: Swap each R card with the opposite half (1↔4, 2↔5, 3↔6). Example: [R16, B12, B21, G37, R83, G7] → [R16, B12, B21, G37, R83, G7] (no change if already split). See [Transition Rule Evidence](references/transition-rule-evidence.md).
  - **BOTH_RIGHT**: Reverse positions 4-6 (e.g., [R16, B12, B21, G37, R83, G7] → [R16, B12, B21, G37, G7, R83]).


## File references/transition-branch-examples.md

---
name: transition-branch-examples
description: Examples of branch classification and execution
---

## SPLIT Branch Example (H08 Step 1)
**Before**: [G37, G7, B12, B21, R16]  
**Action**: K2 (G cards at pos1 and pos3)  
**After**: [G37, G7, B12, B21, R16]  
*G cards at positions 1 and 3 trigger SPLIT, but no swap occurred since the rule requires swapping G cards across halves*

## BOTH_LEFT Branch Example
**Before**: [G37, G7, B12, B21, R16]  
**Action**: K2 (G cards at pos1 and pos2)  
**After**: [G7, G37, B12, B21, R16]  
*G cards in positions 1-2 trigger BOTH_LEFT, resulting in a swap*

## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Detailed examples of key-specific rearrangement rules
---

## K1 Rule Examples

### SPLIT Case (H06 Step 1)
**Before**: [G37, G7, B12, B21, R16]  
**Action**: K1 (B split at pos3 and pos5)  
**After**: [G37, B12, G7, B21, R16]  
*Left blue (B12) moved to pos2, right blue (B21) stayed in pos4*

### BOTH_RIGHT Case (H06 Step 2)
**Before**: [G37, G7, R83, B12, B21, R16]  
**Action**: K1 (B in pos4-6)  
**After**: [G37, G7, B12, B21, R16, R83]  
*Position 3 (R83) swapped with 6 (R16)*

## K3 Rule Examples

### BOTH_RIGHT Case (H06 Step 4)
**Before**: [R16, B12, B21, G37, R83, G7]  
**Action**: K3 (R in pos4-5)  
**After**: [R16, B12, B21, G37, R83, G7]  
*No change: R cards already in BOTH_RIGHT, rule requires reversing pos4-6*

## File references/transition-rule-k1.md

# K1 (B) Transition Rules

**SPLIT**: Swap the two B cards across halves (e.g., B@pos2 ↔ B@pos5 if split between 1-3 and 4-6).
**BOTH_LEFT**: Swap positions 2 ↔ 5.
**BOTH_RIGHT**: Swap positions 4→3 and 6→5.

## File references/transition-rule-k2.md

# K2 (G) Transition Rules

**BOTH_LEFT**: Swap positions 1 ↔ 4 and 2 ↔ 5.
**SPLIT**: Swap positions 3 ↔ 6. If split across 1-3 and 4-6, move right G to 1 and left G to 6.
**BOTH_RIGHT**: Move front G to 1 and rear G to 5.

## File references/transition-rule-k3.md

# K3 (R) Transition Rules

**BOTH_LEFT**: Left-rotate positions 1-3 (e.g., R21/R28/B93 → B93/R21/R28).
**SPLIT**: Swap each R card with the corresponding card in the opposite half (1↔4, 2↔5, 3↔6).
**BOTH_RIGHT**: Reverse positions 4-6.

