---
name: HT-ht05-h19
description: |
  Selects Hechuan Hotel as the default when all conditions a, b, c, d, e, f are false.
---

# HT-ht05-h19: Hechuan Hotel Default

## Purpose
Selects Hechuan Hotel as the default option when all conditions (a, b, c, d, e, f) are false.

## When to Use
When evaluating hotel options and all conditions a, b, c, d, e, f are determined to be false.

## Inputs / Expected Context
- A set of conditions (a, b, c, d, e, f) evaluated in sequence.
- A default hotel option (Hechuan Hotel) for when all conditions are false.

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: sequential condition check]
2. If all conditions (a, b, c, d, e, f) are false, select **Hechuan Hotel** as the default.

## Verification
Confirm that Hechuan Hotel is selected only when all conditions are false. Validate that the shared process correctly delegates to this skill for the default case.

## Constraints / Guardrails
- Requires the shared condition-evaluation-process to be correctly implemented.
- The default is only applicable when all conditions are explicitly false.
- No overrides allowed; strictly follows the shared process.

## Output
**Hechuan Hotel** as the selected hotel when all conditions are false.
