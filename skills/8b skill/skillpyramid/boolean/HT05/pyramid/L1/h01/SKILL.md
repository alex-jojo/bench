---
name: HT-ht05-h01
description: |
  Selects the correct hotel using the standardized condition evaluation process with instance-specific condition-to-hotel mappings.
---

# Hotel Selection for First Visit with Three-Night Stay

## Purpose
Select the appropriate hotel based on the standardized condition evaluation process, with specific focus on first visits and multi-night stays.

## When to Use
When the lead guest's first visit (e = true) and three consecutive nights (c = true) are both true, and the conditions are evaluated in the specified order.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f to evaluate in sequence.
- Default hotel option for when all conditions are false.
- Instance-specific condition-to-hotel mappings (e.g., e → Hechuan Hotel, c → Yunbo Hotel).

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: hotel selection]
2. If the first true condition is **e** (first visit), apply the mapped hotel (e.g., Hechuan Hotel).
3. If the first true condition is **c** (three consecutive nights), apply the mapped hotel (e.g., Yunbo Hotel).
4. If all conditions are false, use the default hotel (e.g., Qinglan Hotel).

## Verification
Confirm that the first true condition's hotel is selected. Validate that the default is used only when all conditions are false.

## Constraints / Guardrails
- Conditions must follow the shared evaluation order (a → b → c → d → e → f).
- Instance-specific mappings override the shared process for conditions e and c.
- The default hotel is only used if all conditions are false.

## Output
The selected hotel based on the first true condition or the default option.
