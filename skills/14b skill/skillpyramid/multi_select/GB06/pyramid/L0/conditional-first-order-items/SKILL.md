---
name: conditional-first-order-items
description: |
  Lower-level atomic skill for including Tea, Cookies, and Tasting Sample when first_order is true
---

# Conditional First-Order Item Inclusion

## Purpose
Conditionally include items a (Tea), b (Cookies), and d (Tasting sample) in gift boxes for first-time customer orders based on the first_order attribute.

## When to Use
When the customer's first_order attribute is explicitly set to true.

## Inputs / Expected Context
- Order slip with first_order: true
- Access to shelf items a, b, and d

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: base item inclusion]
2. Pack one unit of item a (Tea) using pack("a")
3. Pack one unit of item b (Cookies) using pack("b")
4. Pack one unit of item d (Tasting sample) using pack("d")

## Verification
Confirm the box contains exactly one unit each of a, b, and d when first_order: true is detected in the order attributes.

## Constraints / Guardrails
- Only applicable when first_order: true is explicitly confirmed
- Does not consider other attributes like birthday, gift_wrap, or courier
- Does not handle exclusion rules for other items

## Output
A gift box containing exactly one unit each of items a (Tea), b (Cookies), and d (Tasting sample) when first_order: true is detected.
