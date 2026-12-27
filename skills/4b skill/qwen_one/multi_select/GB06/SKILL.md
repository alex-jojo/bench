

```markdown
# Gift Packing Skill

## Applicability
- **a (Tea)**: Always required
- **b (Cookies)**: Always required
- **c (Birthday card)**: Required if `birthday` is true
- **d (Tasting sample)**: Required if `gift_wrap` is true
- **e (Decorative ribbon)**: Required if `gift_wrap` is true
- **f (Extra cushioning pad)**: Required if `gift_wrap` is true
- **x (Brand sticker)**: Not consistently required; unresolved
- **y (Coaster)**: Not consistently required; unresolved

## Packing and Sealing Procedure
1. **Always pack `a` (Tea) and `b` (Cookies)**.
2. **If `gift_wrap` is true**, pack `e` (Decorative ribbon), `f` (Extra cushioning pad), and `d` (Tasting sample).
3. **If `birthday` is true**, pack `c` (Birthday card).
4. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **x (Brand sticker)** and **y (Coaster)** are not consistently required across profiles. Further evidence is needed to determine their inclusion conditions.
- In some cases, extra items (e.g., `x` in R15) may be packed but not required, leading to task failure.
```