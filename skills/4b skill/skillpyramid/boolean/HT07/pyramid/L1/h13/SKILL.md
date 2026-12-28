---
name: HT-ht07-h13
description: |
  Determines contract hotel based on lead guest's first meeting time relative to check-in, delegating to hotel selection condition evaluation.
---

# HT-ht07-h13 - Hotel Selection by Meeting Time

## Purpose
Selects the contract hotel by evaluating conditions a-f in order, delegating to the hotel selection condition evaluation skill when condition a is true.

## When to Use
When condition a (meeting time < 09:00) is true and no higher-priority conditions override this rule.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Other conditions (b, c, d, e, f) are evaluated in order but not overriding this rule

## Workflow
1. Check if condition a is true (meeting time < 09:00)
2. [reuse skill: hotel-selection-condition-evaluation | when: condition a is true | provides: Hotel selection based on conditions a-f]
3. If false, defer to subsequent conditions or default

## Verification
- Confirm meeting time is strictly before 09:00
- Ensure no higher-priority conditions (b, c, d, e, f) are true
- Validate hotel selection matches the first true condition or default

## Constraints / Guardrails
- Only applicable when condition a is true and not overridden by other conditions
- Preserves original condition evaluation order for conditions b-f
- Does not conflict with other condition-based hotel selections

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false
