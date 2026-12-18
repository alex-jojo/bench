---
name: multi-select-gb10-r14
description: |
  Gift Packing Skill (Profile-14) with reused atomic operation for core gift wrap items
---

# Gift Packing Skill (Profile-14)

## Applicability Rules
- **Item 'b' (Cookies):** Required when `first_order` is true.  
  *Observed in R14 (step 1) with `first_order: true`.*  
  *Untested: May also depend on `gift_wrap` or other attributes not tested here.*

- **Item 'd' (Tasting sample):** Required when `gift_wrap` is true.  
  *Observed in R14 (step 2) with `gift_wrap: true`.*  
  *Untested: Could be optional in other profiles with `gift_wrap: true`.*

- **Item 'e' (Decorative ribbon):** Required when `gift_wrap` is true.  
  *Observed in R14 (step 4) with `gift_wrap: true`.*  
  *Untested: Could be optional in other profiles with `gift_wrap: true`.*

- **Item 'c' (Birthday card):** Required only if `birthday` is true.  
  *Excluded in R14 (`birthday: false`), aligning with the rule.*  
  *Untested: Could be included in other profiles with `birthday: true`.*

- **Item 'y' (Coaster):** Never included in this profile.  
  *Unresolved: May depend on `courier` or other attributes not tested here.*

## Packing & Sealing Procedure
1. [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: essential gift wrapping items]
2. Pack `d` (Tasting sample) if `gift_wrap` is true.
3. Pack `e` (Ribbon) if `gift_wrap` is true.
4. Pack `c` (Birthday card) if `birthday` is true.
5. Seal the box only after including all required items and no extras.

## Unresolved Uncertainties
- **Item 'y'** could be influenced by `courier` or other factors.
- **Item 'd' and 'e'** might be always included for `gift_wrap: true`, but this requires validation with other profiles.
