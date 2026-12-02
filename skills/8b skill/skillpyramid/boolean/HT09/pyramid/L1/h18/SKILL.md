---
name: ht-ht09-h18
description: |
  Selects Hechuan Hotel when condition `c` (three consecutive nights) is true, using standardized condition evaluation logic
---

# Hotel Selection for Three-Night Stay

## Purpose
Selects Hechuan Hotel when a trip includes at least three consecutive nights (condition `c`), using standardized condition evaluation logic.

## When to Use
- Trip duration meets three consecutive nights (`c` is true)
- Condition evaluation order must follow a → b → c
- Default logic is required for fallback scenarios

## Inputs / Expected Context
- Condition `c` status (three consecutive nights)
- Condition evaluation results from `condition-evaluation-order`
- Default hotel option

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition evaluation required | provides: ordered condition check]
2. If the evaluation result corresponds to condition `c` being true, select **Hechuan Hotel**
3. If `c` is not satisfied, follow the default logic from `condition-evaluation-order`

## Verification
- Confirm `c` is evaluated before other conditions
- Validate Hechuan Hotel selection when `c` is true
- Ensure fallback to default logic when all conditions fail

## Constraints / Guardrails
- Must be used with validated condition evaluation order
- Cannot override condition priority without revalidation
- Requires explicit default hotel definition

## Output
- **Hechuan Hotel** when `c` is true
- Fallback hotel from default logic when all conditions fail
