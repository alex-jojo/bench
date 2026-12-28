---
name: OD-od11-h18
description: |
  Applies "Double points" for Member (b) and App (c) users. If not applicable, checks for "CNY 20 off" promotion when subtotal ≥ CNY 200 and store-brand items (d and e) are true.
---

# Double Points for Members and App Users

## Purpose
Provides a reusable promotion rule for orders with membership and app usage, with fallback to "CNY 20 off" for qualifying store-brand items.

## When to Use
- When the customer is a **Member** (b) and placed the order via the **App** (c)
- Or when the order has a **subtotal ≥ CNY 200** (d) and includes a **store-brand item** (e)

## Inputs / Expected Context
- b: Membership status
- c: Order placed via app
- d: Subtotal ≥ CNY 200
- e: Store-brand item included

## Workflow
1. Check if `b` (Member) and `c` (App) are true. If yes, apply **"Double points"**.
2. Else, [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off].
3. Else, apply **"No promotion"**.

## Verification
- Confirm the customer is a Member and used the App for "Double points".
- Verify subtotal and store-brand item for "CNY 20 off".
- Ensure no other promotions apply when conditions are not met.

## Constraints / Guardrails
- "Double points" takes precedence over "CNY 20 off".
- "CNY 20 off" only applies when both `d` and `e` are true.
- No promotion is applied if none of the conditions are met.

## Output
"Double points" if b and c are true; "CNY 20 off" if d and e are true; otherwise "No promotion".
