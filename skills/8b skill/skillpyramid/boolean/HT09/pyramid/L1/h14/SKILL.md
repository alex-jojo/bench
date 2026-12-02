---
name: ht-ht09-h14
description: |
  Hotel selection when condition a is true with Yunbo Hotel exclusion
---

# Hotel Selection for Condition a with Yunbo Exclusion

## Purpose
Selects a hotel when condition a (meeting before 09:00 post-check-in) is true while excluding Yunbo Hotel based on observation.

## When to Use
[reuse skill: condition-evaluation-order | when: condition a is true | provides: condition evaluation]
- Condition a is true (meeting time < 09:00)
- Yunbo Hotel is explicitly invalid for this scenario

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Default hotel option (Songting, Hechuan, Qinglan)

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition a is true | provides: condition evaluation]
2. If selected hotel is Yunbo Hotel, exclude it and choose from remaining options
3. Select final hotel from Songting, Hechuan, or Qinglan

## Verification
- Confirm condition a is true (meeting time < 09:00)
- Validate Yunbo Hotel is excluded
- Ensure selection from valid alternatives

## Constraints / Guardrails
- Only applicable when condition a is true
- Requires explicit default options for fallback
- Cannot override condition evaluation order

## Output
- Selected hotel from Songting, Hechuan, or Qinglan
