---
name: od-od02-h20
description: |
  Skill for Instance H20 with reuse for subtotal check
---

# Skill for Instance H20

## Purpose
Apply "Double points" promotion when customer is a Member and placed order through the App, with reuse for subtotal validation

## When to Use
When evaluating promotion eligibility for Instance H20, specifically for the "Double points" promotion

## Inputs / Expected Context
- Customer's membership status (fact b)
- Order placement channel (fact c)
- Merchandise subtotal amount (for potential reuse of subtotal check)

## Workflow
1. Check if customer is a Member (fact b) and placed order through the App (fact c)
2. If both true, apply "Double points" promotion
3. [reuse skill: check-subtotal-for-cny20-off | when: validating promotion eligibility | provides: subtotal threshold verification]

## Verification
Confirm that "Double points" is applied only when both b (Member) and c (App) are true, and that the reuse reference correctly delegates subtotal checks to the shared skill

## Constraints / Guardrails
- Only applies to "Double points" promotion
- Does not consider other factors like subtotal (d), store-brand items (e), or weekend orders (f)
- Reuse reference used for consistent promotion eligibility validation across all promotions

## Output
Boolean indicating whether "Double points" promotion should be applied based on membership and app usage
