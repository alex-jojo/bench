---
name: od-od02-h11
description: |
  **Skill for Instance H11** with reused subtotal check
---

# Check Store-Brand Item and Weekend Order for Free Shipping

## Purpose
Determine if an order qualifies for "Free shipping" when it includes a store-brand item and was placed on a weekend, overriding the "CNY 20 off" promotion

## When to Use
When evaluating promotion eligibility for orders with both a store-brand item (fact e) and weekend placement (fact f)

## Inputs / Expected Context
- Presence of store-brand item (fact e)
- Order placement day (fact f)
- Access to promotion evaluation context with access to fact d

## Workflow
1. Check if both **e** (store-brand item) and **f** (weekend order) are true
   - If true, apply **"Free shipping"** promotion
2. If either **e** or **f** is false:
   - [reuse skill: check-subtotal-for-cny20-off | when: evaluating "CNY 20 off" eligibility | provides: boolean for subtotal ≥ CNY 200]
   - If subtotal ≥ CNY 200, apply **"CNY 20 off"** promotion
   - Else, use default promotion logic

## Verification
- Confirm **e** and **f** are correctly identified
- Validate reuse of check-subtotal-for-cny20-off returns accurate results
- Ensure "Free shipping" takes precedence over "CNY 20 off" when both **e** and **f** are true

## Constraints / Guardrails
- Only applies when **e** and **f** are both true for "Free shipping" override
- Does not consider other factors like membership status or order channel
- Relies on accurate implementation of check-subtotal-for-cny20-off

## Output
Promotion label: either "Free shipping" (if e AND f are true), "CNY 20 off" (if subtotal ≥ CNY 200), or default promotion
