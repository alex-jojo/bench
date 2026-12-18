---
name: multi-select-gb01-r18
description: |
  Gift Packing Skill for Profile: birthday: true, gift_wrap: true, member: false, first_order: true, courier: false
---

## Gift Packing Skill for Profile: birthday: true, gift_wrap: true, member: false, first_order: true, courier: false

### Applicability Rules
- **Items 'c' (Birthday card), 'e' (Decorative ribbon), and 'f' (Extra cushioning pad)**: Handled by [reuse skill: conditional-item-inclusion | when: birthday is true | provides: birthday card inclusion], [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: decorative ribbon inclusion], [reuse skill: conditional-item-inclusion | when: courier is true | provides: extra cushioning pad inclusion].
- **Item 'a' (Tea)**: Required when `gift_wrap` is true (observed in R18: step 2, packed and rewarded).
- **Item 'b' (Cookies)**: Required when `first_order` is true (observed in R18: step 3, packed and rewarded).
- **Items 'd' (Tasting sample), 'x' (Brand sticker), 'y' (Coaster)**: Untested possibilities. No evidence confirms or rules out their inclusion in this profile.

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: birthday card inclusion]
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: decorative ribbon inclusion]
3. [reuse skill: conditional-item-inclusion | when: courier is true | provides: extra cushioning pad inclusion]
4. Pack `a` (Tea) if `gift_wrap` is true.
5. Pack `b` (Cookies) if `first_order` is true.
6. Seal the box **only after** all required items are packed (no extra items allowed).

### Unresolved Uncertainty
- The task in R18 failed despite including `c`, `a`, and `b`, suggesting **additional items** (e.g., `e` for gift wrapping) might be required. However, this is unconfirmed due to lack of successful examples for this profile. Alternative explanations include: (1) incorrect item selection, (2) missing items, or (3) policy exceptions not captured in this trajectory.
