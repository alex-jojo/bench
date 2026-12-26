---
name: OD-od02-h20
description: |
  Applies "Double points" promotion when customer is a Member and ordered via the app.
---

# OD-od02-h20: Double Points Promotion

## Purpose
Applies "Double points" promotion when the customer is a Member and placed the order through the app.

## When to Use
When the customer's membership status is "Member" and the order was placed via the app.

## Inputs / Expected Context
- Membership status (b)
- Order placement method (c)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: b and c | provides: promotion based on first true condition]
The skill delegates to the condition-based-promotion-assignment skill when the customer is a Member (b) and ordered via the app (c). This ensures consistent promotion logic across scenarios.

## Verification
- Confirm the membership status and app usage match the evaluated conditions
- Validate the promotion aligns with the first true condition's rule
- Ensure condition priority is respected

## Constraints / Guardrails
- Only applicable when b (membership) and c (app) are true
- Delegates to the condition-based-promotion-assignment skill for consistent promotion logic
- "No promotion" applies only when all conditions are false

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
