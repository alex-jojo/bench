---
name: ht-ht01-h08
description: |
  Determines hotel selection when condition a (meeting before 09:00 next day) is true, using shared condition evaluation framework
---

# Hotel Selection for Condition A

## Purpose
Identifies hotel when condition a is true by leveraging shared condition evaluation priority framework

## When to Use
- When a meeting occurs strictly before 09:00 on the day after check-in
- When condition a is confirmed true through trip itinerary analysis

## Inputs / Expected Context
- Confirmed true condition a (meeting at 08:45 in example)
- Access to shared condition evaluation framework
- Hotel mapping rules for condition a

## Workflow
1. [reuse skill: condition-evaluation-priority | when: condition a is true | provides: prioritized hotel selection]
2. Verify that the first true condition (a) maps to a non-default hotel
3. Confirm the hotel selection aligns with condition a's specific requirements

## Verification
- Validate that condition a's hotel is selected when applicable
- Ensure dependency on shared condition evaluation framework
- Confirm non-default hotel selection when a is true

## Constraints / Guardrails
- Requires complete condition evaluation framework from shared skill
- Cannot override priority order (a > b > c > d)
- Must use mapped hotel for condition a instead of default
- Preserves condition-specific hotel mappings in child skills

## Output
- Hotel name corresponding to condition a's mapping
