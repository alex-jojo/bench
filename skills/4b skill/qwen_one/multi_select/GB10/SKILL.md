

```markdown
# Gift Packing Skill

## Applicability
- **a (Tea)**: Always included.
- **b (Cookies)**: Always included.
- **c (Birthday card)**: Included if `birthday` is true.
- **d (Tasting sample)**: Included if `gift_wrap` is true and `birthday` is true.
- **e (Decorative ribbon)**: Included if `gift_wrap` is true and `birthday` is true.
- **f (Extra cushioning pad)**: Included if `gift_wrap` is true.
- **x (Brand sticker)**: Never included.
- **y (Coaster)**: Included if `gift_wrap` is true.

## Packing and Sealing Procedure
1. **Pack `a`** (Tea) and **`b`** (Cookies) always.
2. **Pack `c`** (Birthday card) if the order has `birthday: true`.
3. **Pack `f`** (Extra cushioning pad) if `gift_wrap: true`.
4. **Pack `d`** (Tasting sample) and **`e`** (Decorative ribbon) if both `gift_wrap: true` and `birthday: true`.
5. **Pack `y`** (Coaster) if `gift_wrap: true`.
6. **Seal** the box only after confirming exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **`d`** and **`e`** are included in some cases with `gift_wrap: true` and `birthday: true` but not in others (e.g., R03 vs. R13). Further analysis of additional trajectories is needed to resolve this inconsistency.
```