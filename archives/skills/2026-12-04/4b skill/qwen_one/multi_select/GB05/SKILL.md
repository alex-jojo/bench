

```markdown
# Gift Packing Skill

## Applicability
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: Always required.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Always include** `a`, `b`, and `e`.
2. **Include `c`** if the order has `birthday: true`.
3. **Include `f`** if the order has `gift_wrap: true`.
4. **Include `d`** if the order has `first_order: true`.
5. **Exclude `x` and `y`** in all cases.
6. **Seal** the box only when it contains exactly one unit of each required item, with no extras or unneeded items.

## Unresolved Cases
- In **R18** (birthday: false, gift_wrap: true, courier: true), the box included `b`, `e`, `f` but not `a` (contradicting the rule for `a`). This may indicate an exception or a failed attempt where the system incorrectly omitted `a`.
- In **R19** (birthday: true, gift_wrap: true, courier: true), the box included `b`, `e`, `f`, `c`, `d`, `a` but the outcome was false. This suggests a possible rule conflict or an error in the system's validation logic.

## Notes
- The skill is derived from successful sealed boxes across multiple profiles, with exceptions noted where rules may not fully apply.
- The policy requires exact item counts and no extras, so all rules must align with this constraint.
```