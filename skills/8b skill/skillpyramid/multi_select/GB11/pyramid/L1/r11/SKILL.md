---
name: multi-select-gb11-r11
description: |
  Gift-Packing Skill for Profile-09 with Conditional Item Inclusion
---

# Gift-Packing Skill for Profile-09

## Applicability Rules
- **Item c (Birthday card):** Required when `birthday` is true (confirmed by R11, step 1).
- **Item e (Decorative ribbon):** Required when `gift_wrap` is true (confirmed by R11, step 3).
- **Item b (Cookies):** Required when `gift_wrap` is true (confirmed by R11, step 3).
- **Item a (Tea):** Required when `gift_wrap` is true (confirmed by R11, step 3).
- **Items d, f, x, y:** No evidence to establish inclusion conditions. May depend on unobserved attributes or rules.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack item c]
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item e]
3. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item b]
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item a]
5. Seal the box only after including exactly the required items (confirmed by R11, step 5).

## Unresolved Uncertainty
- **Items d, f, x, y:** No observed cases to determine their inclusion conditions. They may be optional or governed by rules not captured in this trajectory.
