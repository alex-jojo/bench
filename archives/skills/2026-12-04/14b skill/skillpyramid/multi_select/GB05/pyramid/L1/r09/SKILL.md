---
name: multi-select-gb05-r09
description: |
  Gift-Packing Skill for Profile-15 with conditional item inclusion
---

# Gift-Packing Skill for Profile-15

## Purpose
Pack gift items for Profile-15 using standard conditional rules for c, e, f and profile-specific logic for other items.

## When to Use
During gift box packing for Profile-15 when evaluating order attributes.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`, `first_order`, `member`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: checking standard gift items | provides: inclusion of c, e, f based on attributes]
2. Pack **a, b, d** if required by untested conditions (e.g., `first_order` or `member`). 
   *Observation*: All were packed in R09, but their inclusion may depend on untested combinations of attributes.
3. Seal the box only when all required items are included (no extra items). 

## Verification
- Confirm that item **c** is present only when `birthday` is true
- Confirm that item **e** is present only when `gift_wrap` is true
- Confirm that item **f** is not included (Profile-15 specific exclusion)
- Confirm that **a, b, d** are included based on untested conditions (e.g., `first_order`, `member`)

## Constraints / Guardrails
- **f** is explicitly excluded in this profile despite shared logic
- This skill only handles items **a, b, d** with uncertain inclusion rules
- Must be combined with `conditional-gift-item-inclusion` for standard item logic
- Does not handle items like **x** or **y**

## Output
A gift box containing:
- **c** (Birthday card) if `birthday` is true
- **e** (Decorative ribbon) if `gift_wrap` is true
- **a, b, d** based on untested conditions
- No **f** (explicit exclusion for Profile-15)
