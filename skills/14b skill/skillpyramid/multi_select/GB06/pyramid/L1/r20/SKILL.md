---
name: multi-select-gb06-r20
description: |
  Provisional Gift-Packing Skill (Instance-specific with first-order delegation)
---

# Provisional Gift-Packing Skill (Instance-specific with first-order delegation)

## Purpose
Pack gift boxes for R20 trajectory with conditional item inclusion based on first_order attribute and explicit gift wrapping/birthday requirements

## When to Use
When processing an order with R20 trajectory characteristics (birthday=true, gift_wrap=true) and any first_order status

## Inputs / Expected Context
- Order slip with attributes: birthday, gift_wrap, first_order
- Shelf items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon)
- Access to lower-level skill: conditional-first-order-items

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: includes a, b, d]
2. Pack `e` (Decorative ribbon) if `gift_wrap` is true
3. Pack `c` (Birthday card) if `birthday` is true
4. Seal the box when all required items are included

## Verification
Confirm:
- Items a, b, d are included when first_order: true (via reuse)
- Item e is included when gift_wrap: true
- Item c is included when birthday: true
- No extra items are present in the box

## Constraints / Guardrails
- Only applies to R20 trajectory (birthday=true, gift_wrap=true)
- Delegates first_order handling to conditional-first-order-items
- Does not handle exclusion rules for other items
- Requires explicit verification of all three conditional inclusion paths

## Output
A gift box containing:
- a (Tea), b (Cookies), d (Tasting sample) when first_order: true (via reuse)
- e (Decorative ribbon) when gift_wrap: true
- c (Birthday card) when birthday: true
