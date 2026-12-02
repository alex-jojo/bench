---
name: multi-select-gb02-r13
description: |
  Skill: Gift Box Packing for Profile-22 with shared ribbon/cushioning logic
---

# Gift Box Packing for Profile-22

## Purpose
Pack items a (Tea), b (Cookies), d (Tasting sample) based on customer attributes, and delegate ribbon/cushioning to shared logic.

## When to Use
- When processing orders with known `first_order`, `member`, `birthday`, `gift_wrap`, and `courier` attributes
- When gift_wrap or courier delivery status is known

## Inputs / Expected Context
- Current order slip with `first_order`, `member`, `birthday`, `gift_wrap`, and `courier` attributes
- Shelf items a (Tea), b (Cookies), d (Tasting sample)
- Access to shared skill `pack-decorative-ribbon-and-cushioning-pad`

## Workflow
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** if `first_order`, `member`, and `courier` are all true.
2. Exclude **c (Birthday card)** when `birthday` is false.
3. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes are set | provides: ribbon/cushioning packing]
4. Seal the box only after all required items are added (no extra copies).

## Verification
- Confirm **a**, **b**, **d** are present when `first_order`, `member`, and `courier` are true
- Confirm **c** is excluded when `birthday` is false
- Verify shared skill correctly adds **e** (if `gift_wrap` is true) and **f** (if `courier` is true)
- Ensure no extra items are included beyond required items

## Constraints / Guardrails
- Only applies to items a, b, d, c, and shared logic for e/f
- Does not handle other packing rules or attributes
- Must be used with `pack-decorative-ribbon-and-cushioning-pad` for full compliance

## Output
- Exactly one unit of a, b, d if `first_order`, `member`, and `courier` are true
- No c when `birthday` is false
- Exactly one unit of e if `gift_wrap` is true
- Exactly one unit of f if `courier` is true
- No other items in the box
