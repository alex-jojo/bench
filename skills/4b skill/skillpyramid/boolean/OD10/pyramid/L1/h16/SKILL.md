---
name: OD-od10-h16
description: |
  Determines promotion based on sequential condition evaluation using all six facts exactly once.
---

# OD-od10-h16

## Purpose
Applies "CNY 20 off" promotion when merchandise subtotal meets criteria, using sequential condition evaluation framework.

## When to Use
- When promotion depends on merchandise subtotal threshold (fact d)
- When sequential condition evaluation is required
- When all six facts (a, b, c, d, e, f) must be used exactly once

## Inputs / Expected Context
- Sequential condition evaluation framework
- Fact d: merchandise subtotal ≥ CNY 200
- Other facts (a, b, c, e, f) for subsequent conditions

## Workflow
[reuse skill: sequential-condition-evaluator when: d provides: "CNY 20 off"]  
Evaluate conditions in sequence: first check if d is true, apply promotion if met. If not, evaluate subsequent conditions using remaining facts.

## Verification
- Confirm d is evaluated first in sequence
- Validate all six facts are used exactly once
- Ensure "CNY 20 off" is applied when d is true

## Constraints / Guardrails
- Conditions must be evaluated in specified order
- All six facts must be used exactly once across conditions
- Default promotion applies only when all conditions fail

## Output
"CNY 20 off" when d is true, otherwise result from sequential condition evaluator
