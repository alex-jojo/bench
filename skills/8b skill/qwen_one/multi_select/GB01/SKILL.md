

```markdown
# Gift Box Packing Skill

## Applicability Rules

- **a (Tea)**: Always included.
- **b (Cookies)**: Always included.
- **f (Extra cushioning pad)**: Always included.
- **c (Birthday card)**: Included if `birthday` is true.
- **e (Decorative ribbon)**: Included if `gift_wrap` is true.
- **d (Tasting sample)**: Included if `courier` is false.
- **x (Brand sticker)**: Included if `member` is true **and** `first_order` is true.
- **y (Coaster)**: Unresolved. Conflicting evidence in R09 (gift_wrap: true, courier: false) shows `y` absent in a successful box, contradicting expected inclusion.

## Packing Procedure
1. Always pack `a`, `b`, and `f`.
2. Add `c` if `birthday` is true.
3. Add `e` if `gift_wrap` is true.
4. Add `d` if `courier` is false.
5. Add `x` only if `member` and `first_order` are both true.
6. Avoid `y` unless further evidence clarifies its condition.

## Unresolved Cases
- **y (Coaster)**: Conflicting observations in R09 (successful box lacks `y` despite `gift_wrap` and `courier` conditions) and R13 (failed box includes `y` with `gift_wrap` and `courier` true). No definitive rule yet.
```