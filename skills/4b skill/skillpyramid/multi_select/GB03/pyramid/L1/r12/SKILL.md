---
name: multi-select-gb03-r12
description: |
  When to use multi-select-gb03-r12.
---

# Gift Packing Skill for Profile-14

## Applicability
- **a (Tea)**: Required if `member` is true and `first_order` is true.
- **b (Cookies)**: Required if `member` is true and `first_order` is true.
- **c (Birthday card)**: [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: c (Birthday card)]
- **d (Tasting sample)**: Required if `gift_wrap` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Unresolved (not included in successful box).
- **x (Brand sticker)**: Unresolved (not included in successful box).
- **y (Coaster)**: Unresolved (not included in successful box).

## Packing and Sealing Procedure
1. **Pack** `a` if `member` and `first_order` are true.
2. **Pack** `b` if `member` and `first_order` are true.
3. **Pack** `d` and `e` if `gift_wrap` is true.
4. **Pack** `c` if `birthday` is true (via [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: c (Birthday card)]).
5. **Seal** when the box contains exactly one unit of each required item (a, b, d, e, c) and no others.

## Unresolved Uncertainty
- **f, x, y**: Not included in the successful box, but their inclusion may depend on unobserved attributes (e.g., `courier`, `birthday`, or store-specific defaults). No evidence rules them out definitively.

## Evidence Cited
- **R12**: Successful box includes `a`, `b`, `d`, `e` when `gift_wrap` is true, `member` and `first_order` are true, and `birthday` is false. No evidence supports inclusion of `c`, `f`, `x`, or `y`.
