---
name: ht-ht01-h15
description: |
  Specialized hotel selection for condition c (3+ consecutive nights) with Yunbo Hotel exclusion
---

# Hotel Selection for Condition C

## Purpose
Identifies the correct hotel when condition c (3+ consecutive nights) is true, ensuring Yunbo Hotel is excluded.

## When to Use
- When evaluating hotel options with condition c as the first true condition
- When excluding Yunbo Hotel for 3+ night stays
- As a specialized rule for condition c scenarios

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Booking duration (at least three consecutive nights)
- Condition evaluation results from shared logic

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a-d evaluated | provides: first true condition]
2. If condition c is the first true condition:
   - Return "Songting Hotel" for condition c (excluding Yunbo Hotel)
3. If any other condition is first true:
   - Follow the shared skill's mapped hotel selection

## Verification
- Confirm Yunbo Hotel is excluded when condition c is true
- Validate hotel selection aligns with shared condition priorities
- Ensure no direct condition checks are reimplemented

## Constraints / Guardrails
- Must use shared condition evaluation framework
- Cannot override condition mappings in the shared skill
- Requires complete condition evaluation before applying this rule
- Only applicable when condition c is the first true condition

## Output
- Hotel name based on condition c evaluation (excluding Yunbo Hotel)
