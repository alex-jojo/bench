---
name: multi-select-gb09-r15
description: |
  Gift-Packing Skill for Store Instance with Reused Cushioning Logic
---

# Gift-Packing Skill for Store Instance

## Purpose
Pack gift items according to order attributes, reusing a dedicated courier cushioning rule.

## When to Use
When processing an order with gift wrapping or specific customer attributes (member status, first order, etc.).

## Inputs / Expected Context
- Order slip with attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Pack items **a, b, d** if the order has `first_order: true` and `courier: true` (as in R15).  
2. [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier: true | provides: pack item f]  
3. Seal the box only when these items are present and no others.  
4. Do not pack items **c, e, x, y** unless explicitly required by untested conditions (e.g., `birthday: true` or `gift_wrap: true`).  

## Verification
- Confirm that item **f** is present in the box when `courier: true` (via reused skill).
- Ensure item **f** is not included when `courier: false`.
- Confirm items **a, b, d** are present when `first_order: true` and `courier: true`.
- Ensure items **c, e, x, y** are excluded unless explicitly required by untested conditions.

## Constraints / Guardrails
- This skill only applies to orders with gift wrapping or specific attributes.
- The `courier` attribute must be explicitly checked for item **f** via the reused skill.
- Does not handle other items or conditions beyond the `courier` and `first_order` attributes for **a, b, d**.

## Output
- A gift box containing items **a, b, d, f** (if applicable) based on order attributes, sealed properly.
