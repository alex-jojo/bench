---
name: multi-select-gb03-r12
description: |
  Provisional Skill for Gift Box Packing (Profile-14) with conditional item inclusion
---

# Provisional Skill for Gift Box Packing (Profile-14)

## Purpose
Pack a gift box with items based on `first_order` status and delegate conditional inclusions to the shared `conditional-item-inclusion` skill.

## When to Use
Used when packing a gift box for a customer with known `first_order` status and order attributes like `birthday`, `gift_wrap`, and `courier`.

## Inputs / Expected Context
- Current order attributes: `first_order`, `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.

## Workflow
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** if `first_order` is true.  
2. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: conditional item inclusion]  
3. Seal the box after adding these items (no extra copies or unrelated items).  

## Verification
- Confirm that **a, b, d** are included when `first_order` is true.  
- Verify that the [reuse skill: conditional-item-inclusion] correctly includes **c (Birthday card)** when `birthday` is true, **e (Decorative ribbon)** when `gift_wrap` is true, and **f (Extra cushioning pad)** when `courier` is true.  
- Ensure that no other items are included unless explicitly required by these conditions.  

## Constraints / Guardrails
- This skill only handles inclusion based on `first_order` and relies on the shared skill for other conditions.  
- Items not specified by these attributes are not included unless handled by other skills.  
- The [reuse skill: conditional-item-inclusion] must be called with the full set of relevant order attributes.  

## Output
A gift box containing **a, b, d** (if `first_order` is true) and items added via the [reuse skill: conditional-item-inclusion] based on the current order's attributes.
