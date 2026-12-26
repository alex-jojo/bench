---
name: multi-select-gb12-r14
description: |
  Gift Packing Skill (Profile-13) with conditional item inclusion and birthday-specific exclusions
---

# Gift Packing Skill (Profile-13)

## Applicability Rules
- **Item b (Cookies)**: Required when `gift_wrap` is true (observed in R14). Untested if this is always required or conditional on other attributes.
- **Item d (Tasting sample)**: Required when `gift_wrap` is true (observed in R14). Untested if this is always required or conditional on other attributes.
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true (observed in R14). Confirmed by R14's successful box.
- **Item a (Tea)**: Required when `first_order` is true (observed in R14). Untested if this is always required or conditional on other attributes.
- **Item c (Birthday card)**: Explicitly excluded in R14 despite `birthday` being true. No evidence confirms or rules out its requirement for `birthday` = true.
- **Item f (Extra cushioning pad)**: No evidence of inclusion or exclusion in R14. Unresolved.
- **Item x (Brand sticker)**: No evidence of inclusion or exclusion in R14. Unresolved.
- **Item y (Coaster)**: No evidence of inclusion or exclusion in R14. Unresolved.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: gift_wrap, first_order, birthday, member | provides: item inclusion rules]
2. If `birthday` is true, explicitly exclude **c (Birthday card)** from the box.
3. Seal only after confirming all required items are included (no extra items).

## Unresolved Uncertainty
- **Item b**: May depend on `gift_wrap` or other attributes (e.g., `member`, `courier`). No conflicting evidence in R14.
- **Items f, x, y**: No observed inclusion or exclusion in R14. May depend on untested attributes or conditions.
