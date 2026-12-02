

```markdown
# Gift-Packing Skill: Birthday and Gift Wrap Conditions

## Applicability
- **a (Tea)**: Always included.
- **b (Cookies)**: Always included.
- **c (Birthday card)**: Included when `birthday` is true and `gift_wrap` is true.
- **d (Tasting sample)**: Included when `birthday` is true or `gift_wrap` is true.
- **e (Decorative ribbon)**: Included when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Always included.
- **x (Brand sticker)**: Unresolved; included in some cases but not consistently tied to attributes.
- **y (Coaster)**: Included when `gift_wrap` is true.

## Packing and Sealing Procedure
1. **Pack `a`, `b`, and `f`** always.
2. **Pack `c`** if `birthday` is true and `gift_wrap` is true.
3. **Pack `d`** if `birthday` is true or `gift_wrap` is true.
4. **Pack `e`** if `gift_wrap` is true.
5. **Pack `y`** if `gift_wrap` is true.
6. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Cases
- **x (Brand sticker)**: No consistent rule found across successful and failed attempts. May depend on other factors not captured in the training data.
- **y (Coaster)**: Inconsistent inclusion in cases with `gift_wrap` false (e.g., R09, R19), suggesting potential exceptions or additional rules.
```