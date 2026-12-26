---
name: HT-ht06-h14
description: |
  **Provisional Skill for Instance H14** with default fallback reference
---

# Provisional Skill for Instance H14

## Purpose
Select Hechuan Hotel when the booking covers at least three consecutive nights (c = true), with a fallback to Qinglan Hotel when all conditions are false

## When to Use
When the trip includes 3 consecutive nights (c = true) and no other conditions override this selection

## Inputs / Expected Context
- Evaluation of condition c (booking covers at least three consecutive nights)
- Explicit determination that conditions a, b, d, e, f are false if fallback is needed

## Workflow
1. Confirm the booking covers at least three consecutive nights (c = true)
2. Select **Hechuan Hotel** as the required accommodation
3. If all conditions (a, c, d, b, e, f) are false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel fallback]

## Verification
- Confirm that condition c was explicitly evaluated as true
- Ensure no other conditions (a, d, b, e, f) were true and would have overridden this selection
- Validate that the fallback mechanism is correctly referenced for edge cases

## Constraints / Guardrails
- Only applicable when condition c is explicitly true
- Cannot override other conditions that would have been triggered earlier in the evaluation sequence
- Fallback to Qinglan Hotel is only invoked when all conditions are explicitly false

## Output
Hechuan Hotel (when c = true) or Qinglan Hotel (when all conditions are false)
