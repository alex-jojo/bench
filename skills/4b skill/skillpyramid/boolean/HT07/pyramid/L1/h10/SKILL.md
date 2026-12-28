---
name: HT-ht07-h10
description: |
  Determines the contract hotel based on the first true condition among a, b, c, d, e, f using a reusable condition evaluation skill.
---

# HT-ht07-h10: Hotel Selection Based on First True Condition

## Purpose
Selects the contract hotel by delegating to a reusable condition evaluation skill that processes conditions a-f in order.

## When to Use
When evaluating hotel selection based on the first true condition among a, b, c, d, e, f. Delegates to a centralized condition evaluation skill for consistent logic.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
[reuse skill: hotel-selection-condition-evaluation | when: evaluating conditions a-f | provides: contract hotel based on first true condition]

## Verification
- Confirm condition a is true before reusing the Songting Hotel rule.
- Ensure conditions b-f are evaluated in order if condition a is false.
- Validate hotel selection matches the first true condition or default.

## Constraints / Guardrails
- Only applies when conditions a-f are evaluated in sequence.
- Preserves original condition evaluation order for all conditions.
- Does not conflict with other condition-based hotel selections.

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false.
