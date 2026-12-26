

```markdown
# Gift-Packing Skill for Store Instance

## Applicability
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required if `birthday` is true.
- **d (Tasting sample)**: Required if `gift_wrap` is true and `courier` is false.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Always required.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Never required.

## Packing and Sealing Procedure
1. **Always include**: `a`, `b`, and `f`.
2. **Conditional inclusion**:
   - If `birthday` is true, include `c`.
   - If `gift_wrap` is true, include `e`.
   - If `gift_wrap` is true and `courier` is false, include `d`.
3. **Exclude**: `x` and `y` in all cases.
4. **Seal** only when the box contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **d (Tasting sample)**: Only included in two successful cases (R12, R16) where `gift_wrap` is true and `courier` is false. No conflicting evidence in other cases. Preserved as a rule based on observed patterns.

## Skill Validation
- **Successful cases** (task_success: true) align with the rules.
- **Unsuccessful cases** (task_success: false) may contain errors but are not used to revise the rules.
```