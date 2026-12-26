---
name: HT-ht12-h02
description: |
  Determine hotel label for instance H02 using standardized condition evaluation with exclusion rule for Songting Hotel
---

# Hotel Selection for Instance H02

## Purpose
Select the correct contract hotel for business trips following the standardized condition evaluation process, with a specific exclusion rule for Songting Hotel when all conditions are true.

## When to Use
When processing business trip itineraries for instance H02, after gathering all six conditions (a-f) and their truth values.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- [reuse skill: standardized-condition-evaluation | when: condition evaluation needed | provides: hotel label based on first true condition]
- Instance-specific rule: When all conditions a-f are true, the selected hotel must not be "Songting Hotel"

## Workflow
1. Use the standardized-condition-evaluation skill to determine the initial hotel label based on the first true condition in the sequence a→b→c→d→e→f.
2. If all conditions are false, apply the default hotel label from the standardized evaluation.
3. Check if all conditions a-f are true:
   - If true, explicitly exclude "Songting Hotel" from the final selection.
   - If false, retain the result from step 1.

## Verification
- Confirm the evaluation follows the strict order a→b→c→d→e→f
- Validate that the selected hotel matches the predefined mapping for the first true condition
- Ensure that when all conditions are true, "Songting Hotel" is explicitly excluded as the final label

## Constraints / Guardrails
- This skill assumes condition-to-hotel mappings are defined separately for instance H02
- The exclusion rule for Songting Hotel only applies when all conditions a-f are true
- Does not handle actual hotel booking or validation of travel details

## Output
The hotel label (Yunbo, Hechuan, or Qinglan) determined by the first true condition or the default value, with "Songting Hotel" excluded when all conditions are true.
