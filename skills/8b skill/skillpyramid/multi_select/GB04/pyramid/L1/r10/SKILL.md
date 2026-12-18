---
name: multi-select-gb04-r10
description: |
  Gift Box Packing Skill with Base Gift Wrap Requirements
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **[reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: a, b, e]**
- **d (Tasting sample)**: Required if `gift_wrap` is true (confirmed in R10).
- **a (Tea)**: Required if `first_order` is true (confirmed in R10).
- **c (Birthday card)**: Never required (birthday is false in R10, and not included).
- **f (Extra cushioning pad)**: Untested possibility; not included in R10.
- **x (Brand sticker)**: Untested possibility; not included in R10.
- **y (Coaster)**: Untested possibility; not included in R10.

## Packing & Sealing Procedure
1. **Reuse base gift wrap items**: When `gift_wrap` is true, invoke `gift-wrap-base-items` to pack `a`, `b`, and `e`.
2. **Pack `d` (Tasting sample)` if `gift_wrap` is true**.
3. **Pack `a` (Tea)` if `first_order` is true** (this may duplicate the base item if `gift_wrap` is also true).
4. **Seal only when the box contains exactly the required items** (no extras, no omissions).

## Unresolved Uncertainty
- **f, x, y**: No evidence confirms or rules out their inclusion. Their necessity depends on untested conditions (e.g., `member`, `courier`, or combinations of attributes).
- **Task failure in R10**: The final box (a, b, d, e) was incorrect, but the exact required items are unresolved. This could imply missing items (e.g., `y`) or excess items (e.g., `a`), but no definitive evidence exists.

## Cited Evidence
- **R10**: `gift_wrap` = true, `first_order` = true, and the failed box included `a`, `b`, `d`, `e` but excluded `c` (birthday card) and other potential items. The task failure suggests missing or extra items, but the exact rule remains unconfirmed.
