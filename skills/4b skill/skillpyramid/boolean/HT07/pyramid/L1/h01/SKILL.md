---
name: HT-ht07-h01
description: |
  Determines the contract hotel by delegating to a condition-evaluation skill, with a reuse reference for the Songting Hotel rule when condition a is true.
---

# HT-ht07-h01 - Hotel Selection with Condition a Check

## Purpose
Selects the contract hotel by delegating condition evaluation to a reusable skill, applying the Songting Hotel rule when condition a is true.

## When to Use
When the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), or when all conditions are false.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: conditions a-f are evaluated | provides: hotel selection]
2. If condition a is true, the Songting Hotel rule is applied through the delegated skill.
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
