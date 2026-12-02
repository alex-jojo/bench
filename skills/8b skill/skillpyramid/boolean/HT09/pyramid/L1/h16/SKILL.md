---
name: ht-ht09-h16
description: |
  Hotel selection for instance H16 with condition-specific overrides
---

# Hotel Selection for Instance H16

## Purpose
Selects the correct hotel based on condition evaluation order and overrides for specific scenarios.

## When to Use
- Condition a (meeting before 09:00 post-check-in) is true
- Condition c (3 consecutive nights) is true
- Songting Hotel is invalid in this condition combination

## Inputs / Expected Context
- Condition a status
- Condition b status
- Condition c status
- Default hotel option

## Workflow
[reuse skill: condition-evaluation-order | when: conditions a/c are true | provides: prioritized hotel selection]
If Songting Hotel is selected by the shared logic:
    - Exclude Songting Hotel due to feedback validation
    - Apply fallback logic to select from Yunbo, Hechuan, or Qinglan based on additional criteria

## Verification
- Confirm condition evaluation order (a → b → c) is delegated to shared skill
- Validate Songting Hotel exclusion in this scenario
- Ensure fallback logic selects from remaining options when primary selection is invalid

## Constraints / Guardrails
- Cannot override condition evaluation order
- Must use condition-evaluation-order as the core logic
- Feedback validation requires additional criteria for final selection

## Output
- Selected hotel from Yunbo, Hechuan, or Qinglan when a and c are true and Songting Hotel is excluded
