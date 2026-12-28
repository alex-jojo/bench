---
name: HT-ht07-h15
description: |
  Determines the correct hotel based on the first true condition, with a reuse reference to the condition evaluation skill.
---

# HT-ht07-h15 - Hotel Selection with Condition Evaluation

## Purpose
Selects the contract hotel based on the first true condition (a → b → c → d → e → f) using a reusable condition evaluation skill.

## When to Use
When evaluating hotel selection based on the first true condition, delegating condition checks to a standardized evaluation skill.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: condition a-f evaluation | provides: Hotel selection based on first true condition]
2. The reused skill handles condition a first, then evaluates b, c, d, e, f in sequence.
3. Output follows the same logic: "Songting Hotel" for condition a, "Yunbo Hotel" for condition c, or default "Qinglan Hotel" if no conditions apply.

## Verification
- Confirm the reuse reference is correctly applied at the first step.
- Validate the reused skill evaluates conditions in the required order (a → b → c → d → e → f).
- Ensure the output matches the first true condition's hotel or default.

## Constraints / Guardrails
- Only applies when condition a is true and not overridden by other conditions.
- Preserves original condition evaluation order for conditions b-f.
- Does not conflict with other condition-based hotel selections.
- Assumes all conditions are mutually exclusive and evaluated in sequence.

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false.
