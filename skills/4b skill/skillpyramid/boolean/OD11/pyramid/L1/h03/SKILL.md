---
name: OD-od11-h03
description: |
  **Skill:**
---

**Skill:**  
Applies "No promotion" by default unless a higher-priority promotion is triggered. Integrates "CNY 20 off" for store-brand items with subtotal ≥ CNY 200.

**Unresolved Alternatives:**  
- The three conditions could involve other combinations of facts (e.g., e, f, or a) instead of b, c, d.  
- The default might apply in other scenarios where different facts are checked.  

**Instance-Specific Guidance:**  
In this case, the three conditions checked were **b (member status)**, **c (order channel)**, and **d (subtotal)**. Since all were false, the default ("No promotion") was applied. If the order had met any of these conditions, the promotion would have been determined accordingly.  

**Supporting Trajectory ID:** H03.

# OD-od11-h03

## Purpose
Applies "No promotion" by default, with a check for "CNY 20 off" promotions for store-brand items with subtotal ≥ CNY 200.

## When to Use
- When the customer is a regular customer (b is false), ordered through the website (c is false), and the merchandise subtotal is less than CNY 200 (d is false)
- Or when the order meets the "CNY 20 off" condition (d and e are true)

## Inputs / Expected Context
- b: Membership status (true = member, false = regular customer)
- c: Order channel (true = app, false = website)
- d: Subtotal ≥ CNY 200 (true = meets threshold, false = below)
- e: Store-brand item included (true = yes, false = no)

## Workflow
1. [reuse skill: cny-20-off-store-brand | when: d and e are true | provides: CNY 20 off promotion]
2. If the above condition is not met, check if the customer is a regular customer (b is false). If true, apply "No promotion".
3. If the above condition is not met, check if the order was placed through the website (c is false). If true, apply "No promotion".
4. If the above condition is not met, check if the subtotal is less than CNY 200 (d is false). If true, apply "No promotion".
5. If none of the above conditions are met, apply "No promotion" as default.

## Verification
- Confirm the customer's membership status (b).
- Confirm the order channel (c).
- Confirm the subtotal meets the threshold (d).
- Confirm the order includes a store-brand item (e).

## Constraints / Guardrails
- Only applies "CNY 20 off" when both d and e are true.
- "No promotion" is applied as default if no higher-priority promotion is triggered.
- Does not override higher-priority promotions (e.g., "Double points" for members).

## Output
"No promotion" applied by default, or "CNY 20 off" for store-brand items with subtotal ≥ CNY 200.
