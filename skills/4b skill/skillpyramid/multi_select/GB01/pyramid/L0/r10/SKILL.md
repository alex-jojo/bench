---
name: multi-select-gb01-r10
description: |
  Gift Packing Skill for Profile-27
---

```markdown
# Gift Packing Skill for Profile-27

## Applicability
- **a (Tea)**: Required if `member` is true.
- **b (Cookies)**: Required if `gift_wrap` is true (unclear, but included in successful box).
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Never required.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack** items based on the following conditions:
   - `c` (Birthday card) if `birthday` is true.
   - `e` (Ribbon) if `gift_wrap` is true.
   - `f` (Cushioning) if `courier` is true.
   - `a` (Tea) if `member` is true.
   - `b` (Cookies) if `gift_wrap` is true (unclear, but included in successful box).
2. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **b (Cookies)**: Its inclusion is not determined by any attribute in this profile. The successful box includes it, but no attribute (birthday, member, first_order, gift_wrap, courier) directly links to its requirement. This may be an exception or an untested possibility.

## Cited Evidence
- **R10**: Successful packing of `e`, `a`, `f`, `c`, `b` under `birthday: true`, `member: true`, `gift_wrap: true`, `courier: true`. The box contains these items, confirming their inclusion based on the stated attributes.
```
