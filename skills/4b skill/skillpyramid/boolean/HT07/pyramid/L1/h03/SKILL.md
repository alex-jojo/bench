---
name: HT-ht07-h03
description: |
  Determines the contract hotel by delegating to hotel-selection-condition-evaluation for condition-based evaluation.
---

# HT-ht07-h03: Hotel Selection Logic

## Purpose
Selects the contract hotel by delegating to a specialized condition evaluator for sequential condition checks.

## When to Use
When evaluating the first true condition (a, b, c, d, e, f) in order, and when the hotel selection logic requires condition-based decision-making.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. Evaluate conditions a, b, c, d, e, f in order.
2. [reuse skill: hotel-selection-condition-evaluation | when: evaluating conditions a-f | provides: selects hotel based on first true condition or default]

## Verification
- Confirm the reuse reference correctly delegates to hotel-selection-condition-evaluation.
- Validate hotel selection matches the first true condition or default.
- Ensure condition evaluation order is preserved.

## Constraints / Guardrails
- Delegates to hotel-selection-condition-evaluation for all condition evaluations.
- Preserves original condition evaluation order.
- Assumes hotel-selection-condition-evaluation is available and correctly implemented.

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false.
