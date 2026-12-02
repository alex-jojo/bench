---
name: HT-ht03-h03
description: |
  Hotel selection for cases where conditions a, b, and c are false
---

# HT-ht03-h03: Hotel Selection for Specific Condition Scenarios

## Purpose
Selects the contract hotel when conditions a (meeting time), b (intercity travel type), and c (trip duration) are false, using the standardized condition evaluation workflow.

## When to Use
- When conditions a, b, and c are explicitly false
- When the default condition evaluation (d → e → f) applies
- When the first true condition among d, e, f determines hotel selection

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (a condition)
- Intercity travel type (b condition)
- Trip duration (c condition)
- Arrival time (d condition)
- First visit status (e condition)
- Party size (f condition)

## Workflow
[reuse skill: condition-evaluation-workflow | when: a, b, c are false | provides: priority-based hotel selection]
1. Confirm conditions a, b, and c are false
2. Trigger the standardized condition evaluation workflow (a → c → d → e → f)
3. Select the hotel based on the first true condition from d, e, f
4. Default to Qinglan Hotel if all conditions (a, c, d, e, f) are false

## Verification
- Confirm the workflow is triggered when a, b, c are false
- Validate hotel selection aligns with the first true condition from d, e, f
- Ensure Qinglan Hotel is selected as default when all conditions are false

## Constraints / Guardrails
- Only applicable when a, b, and c are explicitly false
- Cannot override the standardized condition priority order (a → c → d → e → f)
- Must rely on the workflow's condition-specific hotel mappings
- Default applies only when all conditions (a, c, d, e, f) are false
