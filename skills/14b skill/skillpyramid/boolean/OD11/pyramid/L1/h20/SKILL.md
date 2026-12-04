---
name: OD-od11-h20
description: |
  Evaluate promotion eligibility with conditional checks and fallback
---

# Evaluate Promotion Eligibility for Order H20

## Purpose
Determine the applicable promotion by evaluating three ordered conditions with specific fact requirements, using a shared subtotal validation skill

## When to Use
When assessing promotion eligibility for orders with complex conditional logic involving membership status, order channel, and merchandise thresholds

## Inputs / Expected Context
- Order facts (a, b, c, d, e, f)
- Promotion conditions hierarchy
- [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating "CNY 20 off" condition | provides: boolean for subtotal ≥ CNY200]

## Workflow
1. Check if first condition (a AND b) is true: 
   - If true, apply "Double points" promotion
   - If false, proceed to next condition
2. Check if second condition ([reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating "CNY 20 off" condition | provides: boolean for subtotal ≥ CNY200] AND e) is true:
   - If true, apply "CNY 20 off" promotion
   - If false, proceed to next condition
3. Check if third condition (f AND c) is true:
   - If true, apply "Free shipping" promotion
   - If false, default to "No promotion"

## Verification
Confirm all condition evaluations align with the task definition's fact requirements and fallback logic

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- Reuse reference must only be used for the specific "CNY 20 off" subtotal check
- Default to "No promotion" only when all three conditions fail

## Output
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
