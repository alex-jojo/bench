---
name: gb07-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules
Use the instance's recorded evidence and the following item-specific conditions:

## Item inclusion rules
- **Item a (Tea)**: Required when `member: true` (supported by R01, R02, R04, R05, R09, R10, R18, R19). Excluded otherwise.
- **Item b (Cookies)**: Required when `member: true` (supported by R01, R02, R04, R05, R09, R10, R18, R19). Excluded otherwise.
- **Item c (Birthday card)**: Required when `birthday: true` **and** `gift_wrap: true` (supported by R02, R18, R20). Excluded otherwise.
- **Item d (Tasting sample)**: Always excluded (no rewarded inclusion in any episode; see R05, R09, R10, R19).
- **Item e (Decorative ribbon)**: Required when `gift_wrap: true` (supported by R02, R07, R17, R20). Excluded otherwise.
- **Item f (Extra cushioning pad)**: Required when `courier: true` (supported by R01, R03, R05, R09, R11). Excluded otherwise.
- **Items x (Brand sticker), y (Coaster)**: Always excluded (no rewarded inclusion in any episode; see R06, R12, R14, R15).

## Procedure
1. Evaluate order attributes (birthday, member, courier, gift_wrap, first_order).
2. Pack items based on the above rules.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Key observations
- **R02, R18, R20**: Confirm `birthday: true` and `gift_wrap: true` → item c included.
- **R07, R17, R20**: Confirm `gift_wrap: true` → item e included.
- **R01, R03, R05, R09, R11**: Confirm `courier: true` → item f included.
- **R05, R09, R10, R19**: Confirm `member: true` → items a and b included.
- **R05, R09, R10, R19**: Confirm item d is never required.
- **R06, R12, R14, R15**: Confirm items x and y are never required.
