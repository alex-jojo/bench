---
name: od-od09-h12
description: |
  Applies "No promotion" default when all conditions fail sequential evaluation
---

# Default Promotion Application

## Purpose
Applies the "No promotion" default when all conditions in the evaluation sequence are false.

## When to Use
When sequential condition checks (a-f) fail to trigger any promotion, resulting in the default.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., a → Double points, c AND d → CNY 20 off)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked sequentially | provides: first-true-condition promotion logic]
If the evaluation sequence returns no true conditions, apply "No promotion" as the default.

## Verification
Confirm the promotion is "No promotion" when all conditions are false. Validate that the condition-evaluation-sequence skill was invoked.

## Constraints / Guardrails
- Relies on condition-evaluation-sequence skill for condition ordering and logic
- Requires proper input context for all conditions
- Default only applies when all conditions are explicitly false

## Output
"No promotion"
