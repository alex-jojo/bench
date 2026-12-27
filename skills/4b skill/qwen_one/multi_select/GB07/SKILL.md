

```markdown
# Gift Packing Skill

## Applicability
- **a (Tea)**: Always required
- **b (Cookies)**: Always required
- **c (Birthday card)**: Required when `birthday` is true and `member` is true
- **d (Tasting sample)**: Required when `gift_wrap` is true
- **e (Decorative ribbon)**: Required when `birthday` is true and `gift_wrap` is true
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true or `courier` is true
- **x (Brand sticker)**: Never required
- **y (Coaster)**: Never required

## Packing and Sealing Procedure
1. **Always pack** `a` (Tea) and `b` (Cookies).
2. **If** `birthday` is true:
   - **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
   - **Pack** `c` (Birthday card) if `member` is true.
3. **If** `gift_wrap` is true:
   - **Pack** `d` (Tasting sample) and `f` (Extra cushioning pad).
4. **If** `courier` is true:
   - **Pack** `f` (Extra cushioning pad).

5. **Seal** the box only when it contains exactly one unit of every required item and no others.

## Unresolved Uncertainties
- **c (Birthday card)**: Conflicting cases where `birthday` is true but `c` is not included when `gift_wrap` is false (e.g., R03, R17).
- **d (Tasting sample)**: Included in some `gift_wrap` true cases but not others (e.g., R07, R13).
```