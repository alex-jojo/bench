---
name: multi-select-gb09-r13
description: |
  Gift Box Packing Skill with Conditional Cushioning
---

## Gift Box Packing Skill

### Applicability Rules
- **a (Tea)**: Required when `member` is true.
- **b (Cookies)**: Required when `first_order` is false.
- **d (Tasting sample)**: Required when `birthday` is true.
- **c (Birthday card)**: Possibly required when `gift_wrap` is true (untested; evidence from R13 shows absence when `gift_wrap` is false).
- **e (Decorative ribbon)**: No clear rule established (unresolved).
- **f (Extra cushioning pad)**: [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]
- **x (Brand sticker)**: No clear rule established (unresolved).
- **y (Coaster)**: No clear rule established (unresolved).

### Packing and Sealing Procedure
1. Pack `b` (Cookies) if `first_order` is false.
2. Pack `a` (Tea) if `member` is true.
3. Pack `d` (Tasting sample) if `birthday` is true.
4. Seal the box only after confirming all required items are included and no extras are present.

### Unresolved Uncertainty
- **e, x, y**: No observed examples provide constraints for these items. Their inclusion conditions remain unresolved without additional data.

### Cited Evidence
- **R13**: Task success with `birthday` true, `member` true, `first_order` false, `gift_wrap` false. The box included `a`, `b`, and `d`, excluding `c`, implying `c` may depend on `gift_wrap`.
