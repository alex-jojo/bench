---
name: multi-select-gb03-r06
description: |
  Gift-Packing Skill (Provisional) with conditional item inclusion
---

# Gift-Packing Skill (Provisional)

## Purpose
Pack a gift box based on order attributes like `first_order`, `birthday`, `gift_wrap`, and `courier`, delegating conditional item inclusion to a shared skill.

## When to Use
This skill is used during the packing process when evaluating which items to include in the gift box based on the current order's attributes, including `first_order`, `birthday`, `gift_wrap`, and `courier`.

## Inputs / Expected Context
- Current order attributes: `first_order`, `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.
- Reuse reference to `conditional-item-inclusion` for handling `birthday`, `gift_wrap`, and `courier`.

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** if `first_order` is true.  
2. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, `courier` | provides: conditional inclusion of **c (Birthday card)**, **e (Decorative ribbon)**, and **f (Extra cushioning pad)**]
3. Pack **d (Tasting sample)** if `gift_wrap` is false.  
4. Seal the box **only** when all required items are present and no extras are added.  

## Verification
- Confirm that **a** and **b** are included when `first_order` is true.
- Confirm that **d** is included when `gift_wrap` is false.
- Confirm that the reuse reference correctly includes **c**, **e**, and **f** based on `birthday`, `gift_wrap`, and `courier`.
- Ensure that no other items are included unless explicitly required by the workflow.

## Constraints / Guardrails
- This skill handles `first_order` and `gift_wrap` conditions directly, while delegating `birthday`, `gift_wrap`, and `courier` to the `conditional-item-inclusion` skill.
- Items not specified by these attributes are not included unless handled by other skills.
- The reuse reference must be applied exactly as defined to avoid conflicts.

## Output
A list of items to include in the gift box based on the current order's attributes, with conditional inclusion of **c**, **e**, and **f** via the `conditional-item-inclusion` skill.
