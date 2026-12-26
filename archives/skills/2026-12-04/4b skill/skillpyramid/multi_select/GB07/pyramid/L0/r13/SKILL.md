---
name: multi-select-gb07-r13
description: |
  Gift Packing Skill for Profile-09
---

```markdown
# Gift Packing Skill for Profile-09

## Applicability
- **a (Tea)**: Required when `birthday` is true.
- **b (Cookies)**: Required when `birthday` is true.
- **c (Birthday card)**: Not required in this profile (untested possibility).
- **d (Tasting sample)**: Never required.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Never required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing & Sealing Procedure
1. **Pack `e`** if `gift_wrap` is true (confirmed in R13).
2. **Pack `a`** if `birthday` is true (confirmed in R13).
3. **Pack `b`** if `birthday` is true (confirmed in R13).
4. **Seal** the box only after all required items are packed once (as in R13).

## Unresolved Uncertainty
- **c (Birthday card)**: Not included in R13, but may be required in other profiles (e.g., if `first_order` is true or `member` is true). No evidence rules this out definitively.

## Evidence
- **R13**: Sealed box contains `a`, `b`, `e` (successful task). `c` is absent, aligning with `gift_wrap` and `birthday` being true but `first_order` and `member` being false.
```
