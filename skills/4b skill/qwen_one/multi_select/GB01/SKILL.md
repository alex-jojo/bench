

```markdown
# Gift Packing Skill

## Applicability
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `gift_wrap` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Pack `a` and `b`** regardless of order attributes.
2. **Pack `c`** only if `birthday` is true.
3. **Pack `d`, `e`, and `f`** only if `gift_wrap` is true.
4. **Do not pack `x` or `y`** in any case.
5. **Seal** the box only after all required items are packed once, with no extra items.

## Unresolved Uncertainty
- **f (Extra cushioning pad)**: Conflicting evidence exists in R09 (gift_wrap true, f not included in successful box). This suggests f may be required under additional conditions (e.g., `courier` true), but no consistent pattern is evident across trajectories.
```