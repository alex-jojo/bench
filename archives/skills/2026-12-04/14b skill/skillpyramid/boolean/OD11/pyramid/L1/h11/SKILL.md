---
name: OD-od11-h11
description: |
  Evaluate promotion eligibility for Instance H11 using ordered conditions
---

# Evaluate Promotion for Instance H11

## Purpose
Determine the correct promotion label by evaluating conditions in sequence, prioritizing "Double points" when applicable

## When to Use
When processing order H11 with known observations: first order (a), member status (b), app placement (c), non-store-brand item (e), and weekend placement (f)

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), e (store-brand item status), f (weekend order)
- [reuse skill: check-merchandise-subtotal-for-cny20-off | when: merchandise subtotal check | provides: boolean result for CNY 200 threshold]

## Workflow
1. Evaluate conditions in sequence:
   - Check if condition 1 (a=true) triggers "Double points"
   - If false, check condition 2 (f=true) for weekend promotions
   - If false, check condition 3 (d≥CNY200) using the shared subtotal validation
2. Apply the first true condition's promotion label
3. If all conditions false, apply default "No promotion"

## Verification
Confirm that condition evaluation follows strict priority order and that the shared subtotal check is only used for the third condition

## Constraints / Guardrails
- Must follow strict condition evaluation order
- Cannot assume "CNY 20 off" unless a is explicitly false
- Must use shared skill only for the third condition's subtotal check

## Output
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
