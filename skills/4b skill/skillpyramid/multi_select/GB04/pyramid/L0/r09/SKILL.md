---
name: multi-select-gb04-r09
description: |
  Gift Packing Skill for Profile-28
---

```markdown
# Gift Packing Skill for Profile-28

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **f (Extra cushioning pad)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Not required (birthday is false).
- **x (Brand sticker)**: Unresolved (no clear attribute links).
- **y (Coaster)**: Unresolved (no clear attribute links).

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `d`, `f` if `first_order` is true.
2. **Pack** `e` if `gift_wrap` is true.
3. **Seal** the box only when it contains exactly one unit of each required item (no extras, no missing items).

## Unresolved Uncertainty
- **x** and **y** have no confirmed inclusion rules based on the provided trajectory. They may be required under other untested conditions (e.g., `member` or `courier` attributes), but no evidence supports this.
- The policy may require additional items not explicitly tied to the observed attributes, but this remains unverified.

## Evidence
- **R09**: When `gift_wrap` is true, `e` must be included (missing in this episode caused task failure). When `first_order` is true, `a`, `b`, `d`, `f` are required (packed correctly in this episode).
- **Constraints**: A single example does not confirm universal rules, but the fixed policy implies `e` is required for `gift_wrap` and `a`, `b`, `d`, `f` for `first_order`.
```
