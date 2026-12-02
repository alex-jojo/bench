---
name: HT-ht03-h15
description: |
  Selects Songting Hotel when condition a (meeting before 09:00) is true, using the standardized condition evaluation workflow
---

# Hotel Selection for Condition a

## Purpose
Selects Songting Hotel when condition a (meeting starts strictly before 09:00 on the day after check-in) is true, using the standardized condition evaluation workflow.

## When to Use
- When evaluating trip itineraries where condition a is true
- When the first true condition in the priority order (a → c → d → e → f) is condition a

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (a condition)
- Trip duration (c condition)
- Arrival time (d condition)
- First visit status (e condition)
- Party size (f condition)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a → c → d → e → f | provides: first true condition]
2. If condition a is the first true condition, select **Songting Hotel**
3. If any other condition is met first, defer to the corresponding condition's hotel selection rule

## Verification
- Confirm Songting Hotel is selected when condition a is the first true condition
- Ensure workflow correctly delegates to the condition-evaluation-workflow
- Validate that condition a takes priority over other conditions when true

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation order
- Cannot override the standardized condition evaluation workflow
- Requires proper context about meeting times and check-in dates
- Must reference condition-specific hotel mappings from implementing skills
