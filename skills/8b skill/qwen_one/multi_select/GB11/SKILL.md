

```markdown
# Gift-Packing Skill

## Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is true or `courier` is true.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required when `birthday` is true and `gift_wrap` is true.
- **d (Tasting sample)**: Required when `courier` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **y (Coaster)**: Required when `gift_wrap` is true.

## Packing and Sealing Procedure
1. **Pack `b` (Cookies)** first as it is always required.
2. **Pack `d` (Tasting sample)** if `courier` is true.
3. **Pack `a` (Tea)** if `gift_wrap` or `courier` is true.
4. **Pack `f` (Extra cushioning pad)** if `courier` is true.
5. **Pack `e` (Decorative ribbon)** if `gift_wrap` is true.
6. **Pack `y` (Coaster)** if `gift_wrap` is true.
7. **Pack `c` (Birthday card)** only if `birthday` is true and `gift_wrap` is true.
8. **Seal** the box after confirming all required items are included.

## Unresolved Uncertainty
- **Item `c` (Birthday card)**: Conflicting cases exist where `birthday` is true but `c` is not included (e.g., R05). Further data is needed to resolve if `c` requires additional conditions beyond `birthday` and `gift_wrap`.
- **Item `a` (Tea)**: Inconsistent inclusion in cases with `gift_wrap` or `courier` (e.g., R18). May depend on other attributes not yet identified.
```