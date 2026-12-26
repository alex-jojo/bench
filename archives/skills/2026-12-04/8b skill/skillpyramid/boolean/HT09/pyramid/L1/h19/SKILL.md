---
name: ht-ht09-h19
description: |
  Selects Yunbo Hotel when the lead guest's first visit to the destination city (fact e) is true, leveraging standardized condition evaluation logic
---

# Hotel Selection for First Visit

## Purpose
Selects Yunbo Hotel when the lead guest's first visit to the destination city (fact e) is true, while leveraging standardized condition evaluation logic for consistency.

## When to Use
- Hotel selection requires fact e (first visit) as a priority condition
- Standardized condition evaluation order (a → b → c) is already implemented
- Default logic needs to be explicitly defined for first-visit scenarios

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Fact e status (first visit)
- Default hotel option

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions a, b, c | provides: ordered condition check]
2. If all conditions (a, b, c) are false:
   3. Check if fact e (first visit) is true
   4. If true, select Yunbo Hotel
   5. If false, apply default hotel logic

## Verification
- Confirm condition evaluation order (a → b → c) is preserved
- Validate first-visit override logic when fact e is true
- Ensure default logic applies when all conditions and fact e are false

## Constraints / Guardrails
- Must be used with existing condition-to-hotel mappings
- Fact e override takes precedence over standard condition evaluation
- Default logic must be explicitly defined for non-first-visit cases

## Output
- Selected hotel based on first true condition, fact e override, or default logic
