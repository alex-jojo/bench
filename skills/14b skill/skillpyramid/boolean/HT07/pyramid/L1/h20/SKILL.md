---
name: HT-ht07-h20
description: |
  **Skill:**
---

When the lead guest is visiting the destination for the first time (e = true) **and** the stay covers at least three consecutive nights (c = true), select the hotel associated with this condition. In this case, the submitted label "Qinglan Hotel" was incorrect, confirming that the correct hotel for this condition is not Qinglan.  

# First-Visit-Three-Night-Hotel-Selection

## Purpose
Determine the hotel selection when the lead guest is visiting for the first time (e = true) and the stay includes at least three consecutive nights (c = true).

## When to Use
This skill is used when both e = true and c = true, and the default Qinglan Hotel selection is not applicable.

## Inputs / Expected Context
- e = true (first visit)
- c = true (3+ consecutive nights)
- All other conditions (a, b, d, f) must be false or not applicable
- No prior conditions in the evaluation order (a → b → c → default) have been triggered

## Workflow
1. Verify that e = true (first visit) and c = true (3+ consecutive nights).
2. Confirm that conditions a, b, d, and f are false or not applicable.
3. If conditions are met, select the hotel associated with this rule (not Qinglan).
4. If no specific hotel is defined for this condition, [reuse skill: default-qinglan-hotel-selection | when: all conditions (a-f) are false | provides: default Qinglan Hotel selection].

## Verification
- Ensure e = true and c = true.
- Confirm that conditions a, b, d, and f are false.
- Validate that the selected hotel is not Qinglan (as confirmed by historical feedback).
- If default is used, verify all six conditions (a-f) are explicitly false.

## Constraints / Guardrails
- This rule only applies when e = true and c = true.
- Does not override conditions a, b, or d if they are true.
- Falls back to default-qinglan-hotel-selection only when all six conditions are false.

## Output
Hotel selection determined by this rule (not Qinglan) or default Qinglan Hotel if all conditions are false.
