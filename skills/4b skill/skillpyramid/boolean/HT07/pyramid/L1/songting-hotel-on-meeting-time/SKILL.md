---
name: songting-hotel-on-meeting-time
description: |
  Selects Songting Hotel when condition a is true, delegating to the condition evaluation skill for full logic.
---

# Songting Hotel - Meeting Time Rule

## Purpose
Selects Songting Hotel when condition a is true, leveraging the condition evaluation skill for comprehensive logic.

## When to Use
When condition a (meeting before 09:00) is true and no higher-priority conditions override this rule.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Other conditions (b, c, d, e, f) are evaluated in order but not overriding this rule

## Workflow
1. Check if condition a is true (meeting time < 09:00)
2. [reuse skill: hotel-selection-condition-evaluation | when: condition a is true | provides: Songting Hotel]
3. If condition a is false, defer to subsequent conditions or default

## Verification
- Confirm meeting time is strictly before 09:00
- Ensure no higher-priority conditions (b, c, d, e, f) are true
- Validate hotel selection matches the first true condition

## Constraints / Guardrails
- Only applicable when condition a is true and not overridden by other conditions
- Preserves original condition evaluation order
- Does not conflict with other condition-based hotel selections

## Output
"Songting Hotel"
