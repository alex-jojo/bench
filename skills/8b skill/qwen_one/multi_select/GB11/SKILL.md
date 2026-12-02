

```markdown
# Gift Box Packing Skill

## Applicability Rules
- **a (Tea)**: Always required.
- **b (Cookies)**: Always required.
- **c (Birthday card)**: Required if `birthday` is true **and** `gift_wrap` is true.
- **d (Tasting sample)**: Always required.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Required if `member` is true **and** `gift_wrap` is true.
- **y (Coaster)**: Required if `gift_wrap` is true **and** `courier` is false (unresolved: conflicting examples in R09 and R11).

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d` in any order.
2. **Add** `c` if `birthday` and `gift_wrap` are true.
3. **Add** `e` if `gift_wrap` is true.
4. **Add** `f` if `courier` is true.
5. **Add** `x` if `member` and `gift_wrap` are true.
6. **Add** `y` if `gift_wrap` is true and `courier` is false (unresolved).
7. **Seal** the box **only** after confirming all required items are included and no extras are present.

## Unresolved Cases
- **y (Coaster)**: Conflicting examples in R09 (included with `gift_wrap` true, `courier` false) and R11 (excluded with same conditions). Further data needed to resolve.
```