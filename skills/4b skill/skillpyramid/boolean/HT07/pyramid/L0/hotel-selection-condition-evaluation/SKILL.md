---
name: hotel-selection-condition-evaluation
description: |
  Evaluates conditions a-f in sequence to determine contract hotel, with Songting Hotel rule for condition a.
---

# Hotel Selection Condition Evaluation

## Purpose
Selects the contract hotel by evaluating conditions a-f in order, applying the Songting Hotel rule when condition a is true.

## When to Use
When determining the contract hotel based on the first true condition among a, b, c, d, e, f, with a specific rule for condition a.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. Check if condition a is true (meeting time < 09:00). If true, [reuse skill: songting-hotel-on-meeting-time | when: condition a is true | provides: Songting Hotel].
2. If condition a is false, evaluate conditions b, c, d, e, f in order. Use the first true condition's hotel.
3. If all conditions are false, default to "Qinglan Hotel".

## Verification
- Confirm condition a is true before reusing the Songting Hotel rule.
- Ensure conditions b-f are evaluated in order if condition a is false.
- Validate hotel selection matches the first true condition or default.

## Constraints / Guardrails
- Only applies when condition a is true and not overridden by other conditions.
- Preserves original condition evaluation order for conditions b-f.
- Does not conflict with other condition-based hotel selections.

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false.
