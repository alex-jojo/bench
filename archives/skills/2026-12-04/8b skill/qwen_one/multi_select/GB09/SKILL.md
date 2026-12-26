

```markdown
# Gift Packing Skill

## Applicability Rules
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `courier` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Required if `gift_wrap` is true.
- **y (Coaster)**: Required if `gift_wrap` is true.

## Packing & Sealing Procedure
1. Pack **a** and **b** first (always required).
2. Add **c** if `birthday` is true.
3. Include **d** if `courier` is true.
4. Add **e**, **x**, and **y** if `gift_wrap` is true.
5. Include **f** if `courier` is true.
6. Seal the box once all required items are packed.

## Unresolved Uncertainty
- **Item d (Tasting sample)**: Conflicting evidence in R08 (courier false, d included) and R03 (courier true, d excluded). Requires further analysis.
- **Item f (Extra cushioning pad)**: Included in R08 (courier false) but excluded in R03 (courier true). Potential rule inconsistency.
- **Item x (Brand sticker)**: Included in R05 (gift_wrap true) but excluded in R03 (gift_wrap true). Possible counterexamples.
```