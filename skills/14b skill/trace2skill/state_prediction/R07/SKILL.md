# Complete skill directory

## File SKILL.md

---
name: r07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Evaluation Workflow
1. **Identify the inspection pair** from `inspection_pairs` using the action button
2. **Evaluate relationship state** of the pair's stations:
   - direct: track exists between them
   - indirect: connected via other stations
   - disconnected: no connection exists
3. **Determine operation** based on relationship:
   - direct → remove the track
   - disconnected → add the track
   - indirect → no edit required
4. **Apply edit exclusively to the inspection pair's track**, ignoring other tracks

### Button-Specific Rules with Exceptions
- **K1 (AB)**:
  - Direct: Remove AB
  - Disconnected: Add AC (as in H02 step 7)
  - Indirect: Remove BD (as in H02 step 5)
- **K2 (CD)**:
  - Direct: Remove CD
  - Disconnected: Add BE (as in H02 step 2)
  - Indirect: Remove AD (as in H02 step 6)
- **K3 (BE)**:
  - Direct: Remove BE
  - Disconnected: Add DE (as in H02 step 1)
  - Indirect: Add BE (as in H09 step 3)

### Validation Checkpoints
1. Confirm the action's inspection pair (e.g., K2 → CD).
2. Classify the pre-press relationship strictly based on the inspection pair.
3. Apply the rule: add/remove the inspection pair's track only (or specific exceptions for K3).
4. Verify the post-edit state matches the rule's expected outcome.

### Rule Table Reference
See [transition examples](references/transition-examples.md) for button-specific behavior patterns.
See [references/transition-rules.md](references/transition-rules.md) for detailed examples of correct/incorrect actions and rule application.
See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for example cases showing correct track edits for each relationship type.


## File references/transition-examples.md

---
name: transition-examples
description: Button-specific edit patterns based on inspection pair relationships
---

## K1 (AB Inspection Pair)
- **Direct AB**: Add CE (as in H02 step 3)
- **Indirect AB**: Remove BD (as in H02 step 5)
- **Disconnected AB**: Add AC (as in H02 step 7)

## K2 (CD Inspection Pair)
- **Disconnected CD**: Add BE (as in H02 step 2)
- **Indirect CD**: Remove AD (as in H02 step 6)
- **Direct CD**: Remove CD (as in H02 step 4)

## K3 (BE Inspection Pair)
- **Disconnected BE**: Add DE (as in H02 step 1)
- **Direct BE**: Remove BE
- **Indirect BE**: Add BE (as in H09 step 3)

## File references/transition-rule-evidence.md

---
title: Transition Rule Examples
---

## Example 1: Disconnected → Add Specific Track
**Inspection Pair:** K3 (BE)  
**Pre-state:** BE absent, other tracks arbitrary  
**Action:** Press K3  
**Correct Edit:** Add DE (as in H02 step 1)  
**Error Case:** Agent added BE instead (violates H02 rule)

## Example 2: Indirect → Add Inspection Pair Track
**Inspection Pair:** K3 (BE)  
**Pre-state:** BE connected via C  
**Action:** Press K3  
**Correct Edit:** Add BE  
**Error Case:** Agent added DE instead (violates indirect rule)

## File references/transition-rules.md

---
name: transition-rules-examples
description: Detailed examples of rule application for direct/indirect/disconnected cases
---

## Rule Application Examples

### Direct Relationship (AB exists)
**Action:** K1 (AB)  
**Pre-state:** AB exists (direct)  
**Correct edit:** Remove AB  
**Incorrect:** Editing CE, BD, etc.

### Disconnected Relationship (B-E disconnected)
**Action:** K3 (BE)  
**Pre-state:** No BE track  
**Correct edit:** Add DE (as in H02 step 1)  
**Incorrect:** Removing existing tracks (e.g., BD)

### Goal Alignment Check
**Example:** Goal includes CD  
**Action:** K2 (CD)  
**Rule:** Remove CD (if required)  
**Error:** Removing CD when goal requires it

