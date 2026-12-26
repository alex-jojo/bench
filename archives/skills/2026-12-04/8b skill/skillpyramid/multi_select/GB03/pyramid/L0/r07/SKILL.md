---
name: multi-select-gb03-r07
description: |
  Gift Packing Skill (Profile-02)
---

```markdown
## Gift Packing Skill (Profile-02)

### Applicability Rules
- **a (Tea)**: Always required. Confirmed in R07 (packed, reward 1).
- **b (Cookies)**: Always required. Confirmed in R07 (packed, reward 1).
- **c (Birthday card)**: Required **only if** `birthday` is true. **Excluded in this case** (birthday: false, packed but task failed).
- **d (Tasting sample)**: Required **if** `gift_wrap` is false. Confirmed in R07 (packed, reward 1).
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true. **Untested** (no examples with `gift_wrap` true).
- **f (Extra cushioning pad)**: Required **if** `courier` is true. **Untested** (no examples with `courier` true).
- **x (Brand sticker)**: Required **if** `member` is true. **Unconfirmed** (not packed in R07, but `member` is true).
- **y (Coaster)**: Required **if** `courier` is true. **Untested** (no examples with `courier` true).

### Packing & Sealing Procedure
1. Pack `a`, `b`, and `d` **always** (confirmed in R07).
2. Pack `c` **only if** `birthday` is true (excluded here due to `birthday`: false).
3. Avoid packing `e`, `f`, `x`, or `y` unless their respective conditions (`gift_wrap`, `courier`, or `member`) are met.
4. Seal when the box contains exactly the required items (no extra units).

### Unresolved Uncertainty
- **`x` (Brand sticker)**: No evidence confirms or denies its inclusion when `member` is true. Could be required or optional.
- **`e`, `f`, `y`**: No historical examples with `gift_wrap` or `courier` set to true. Their inclusion rules remain untested.
- **`c`**: Packed in R07 despite `birthday` being false, but task failure suggests it may be optional or incorrectly included here.

### Cited Evidence
- **R07**: Packed `a`, `b`, `d`, and `c` (reward 1 for `a`, `b`, `d`; reward 0 for `c`). Task failed due to incorrect final box.
```
