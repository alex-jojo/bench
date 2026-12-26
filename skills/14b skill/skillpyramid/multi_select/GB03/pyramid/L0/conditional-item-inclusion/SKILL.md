---
name: conditional-item-inclusion
description: |
  Skill to include items based on order attributes like birthday, gift_wrap, and courier.
---

# Conditional Item Inclusion

## Purpose
Determine and include specific items in the gift box based on the presence of order attributes such as `birthday`, `gift_wrap`, and `courier`.

## When to Use
This skill is used during the packing process when evaluating which items to include in the gift box based on the current order's attributes.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.

## Workflow
[reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: conditional item inclusion logic]
1. Check if `birthday` is true. If so, include item `c` (Birthday card).
2. Check if `gift_wrap` is true. If so, include item `e` (Decorative ribbon).
3. Check if `courier` is true. If so, include item `f` (Extra cushioning pad).
4. Do not include any other items unless specified by additional attributes or rules.

## Verification
- Confirm that item `c` is included when `birthday` is true.
- Confirm that item `e` is included when `gift_wrap` is true.
- Confirm that item `f` is included when `courier` is true.
- Ensure that no other items are included unless explicitly required by other conditions.

## Constraints / Guardrails
- This skill only handles inclusion based on `birthday`, `gift_wrap`, and `courier`. Other conditions are outside its scope.
- Items not specified by these attributes are not included unless handled by other skills.

## Output
A list of items to include in the gift box based on the current order's attributes.
