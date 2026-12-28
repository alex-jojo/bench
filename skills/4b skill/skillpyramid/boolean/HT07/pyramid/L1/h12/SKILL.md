---
name: HT-ht07-h12
description: |
  Selects hotel based on first true condition (a, d, etc.) using delegated condition evaluation.
---

# HT-ht07-h12 - Hotel Selection with Condition Evaluation

## Purpose
Selects the contract hotel based on the first true condition (a, d, etc.) by delegating to a centralized condition evaluation skill.

## When to Use
When evaluating hotel selection based on the first true condition (a, d, etc.) and delegating condition evaluation to a centralized skill.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: conditions a-f are evaluated | provides: hotel selection]
2. The delegated skill handles condition a (Songting Hotel rule) and subsequent conditions in order.

## Verification
- Confirm condition a is properly evaluated before delegating to the centralized skill.
- Validate the delegated skill correctly applies the Songting Hotel rule for condition a.
- Ensure conditions b-f are evaluated in order if condition a is false.
- Confirm hotel selection matches the first true condition or default.

## Constraints / Guardrails
- Only delegates to the centralized skill for condition evaluation.
- Preserves original condition evaluation order (a → d → b/c/e/f → default).
- Does not conflict with other condition-based hotel selections.
- Ensures reuse of the centralized condition evaluation skill.

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false.
