---
name: HT-ht07-h02
description: |
  Determines the contract hotel by delegating to a shared condition-evaluation skill, ensuring condition a's Songting Hotel rule is applied first.
---

# HT-ht07-h02 Rewritten Skill

## Purpose
Determine the contract hotel by delegating to a shared condition-evaluation skill, ensuring condition a's Songting Hotel rule is applied first.

## When to Use
When evaluating hotel selection based on the first true condition among a, b, c, d, e, f, particularly when condition a (meeting time) is true.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: any condition is true | provides: hotel selection based on conditions]
   - This skill evaluates conditions a-f in sequence, applying the Songting Hotel rule for condition a.
2. If no conditions are true, use the default hotel selection logic.

## Verification
- Confirm condition a is true before reusing the Songting Hotel rule.
- Ensure conditions b-f are evaluated in order if condition a is false.
- Validate hotel selection matches the first true condition or default.

## Constraints / Guardrails
- Only applicable when condition a is true and not overridden by other conditions.
- Preserves original condition evaluation order for conditions b-f.
- Does not conflict with other condition-based hotel selections.

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false.
