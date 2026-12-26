---
name: od-od02-h19
description: |
  **Skill for Instance H19** with reused subtotal check
---

# Skill for Instance H19

## Purpose
Determine the correct promotion when **a (first order)**, **b (Member)**, and **c (app order)** are all true, delegating subtotal checks to a shared operation

## When to Use
When evaluating promotion eligibility for orders where **a, b, c** are true, and other conditions like **d** (subtotal ≥ CNY 200) are untested

## Inputs / Expected Context
- Order facts: a (first order), b (Member), c (app order)
- Access to promotion evaluation context including merchandise subtotal (for potential reuse)

## Workflow
1. Confirm **a (first order)**, **b (Member)**, and **c (app order)** are all true
2. [reuse skill: check-subtotal-for-cny20-off | when: evaluating promotion eligibility | provides: subtotal threshold check]
3. If **a AND b AND c** are true, apply **"Double points"** promotion
4. If **d** (subtotal ≥ CNY 200) is true, apply **"CNY 20 off"** promotion (via reuse)
5. The first true condition determines the final promotion

## Verification
- Confirm **a, b, c** are true in H19 context
- Validate **d** is false in H19 (as per evidence)
- Ensure "Double points" is selected as the first true condition

## Constraints / Guardrails
- Only applies to orders where **a, b, c** are true
- Does not override other conditions if they are true
- Subtotal check via reuse is optional and only used when needed

## Output
Promotion label "Double points" when **a, b, c** are true, with potential reuse of subtotal check for other conditions
