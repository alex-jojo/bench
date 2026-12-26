---
name: multi-select-gb09-r19
description: |
  Provisional Skill for Gift Box Packing with Reused Courier Cushioning
---

# Provisional Skill for Gift Box Packing with Reused Courier Cushioning

## Purpose
Pack a gift box with items based on order attributes, reusing an atomic skill for courier cushioning.

## When to Use
When processing an order with `birthday: true` and `gift_wrap: true`, requiring specific item inclusions and exclusions.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`, `first_order`, `member`.
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster).

## Workflow
1. Pack **a (Tea)**, **b (Cookies)**, and **c (Birthday card)** when `birthday: true`.  
2. **Avoid** packing **d (Tasting sample)** under the same conditions.  
3. Check if `courier: true`. If true, [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: pack item f].  
4. Seal the box **only** when it contains **exactly one unit of a, b, and c** (no extras, no omissions).  

## Verification
- Confirm **a**, **b**, and **c** are present when `birthday: true`.  
- Ensure **d** is excluded when `birthday: true`.  
- Validate item **f** is included if `courier: true` (via reused skill).  

## Constraints / Guardrails
- **d** is explicitly excluded when `birthday: true`.  
- **e** is not required by this skill, though `gift_wrap: true` may imply other rules.  
- This skill does not handle `first_order` or `member` attributes.  

## Output
- A sealed gift box with **a**, **b**, and **c** (if `birthday: true`), and **f** (if `courier: true`).  
- Task success depends on exact item counts and exclusion of unrequired items.
