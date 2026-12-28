---
name: multi-select-gb04-r14
description: |
  Skill: Gift Box Packing Policy for Profile-13
---

```markdown
### Skill: Gift Box Packing Policy for Profile-13

**Applicability:**
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `first_order` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **d (Tasting sample):** Never required.
- **f (Extra cushioning pad):** Never required.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `c`, and `e` based on the order attributes:
   - `first_order` (true) → include `a` and `b`.
   - `birthday` (true) → include `c`.
   - `gift_wrap` (true) → include `e`.
2. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of `a` and `b` depends on `first_order`, but no evidence rules out alternative conditions (e.g., `member` or `courier` attributes). 
- The absence of `d`, `f`, `x`, and `y` in the successful box does not confirm they are never required; other scenarios might necessitate them.

**Cited Evidence:**
- **R14 (Step 1-4):** Items `a`, `b`, `c`, and `e` were packed in a successful attempt with `first_order` = true, `birthday` = true, and `gift_wrap` = true. The sealed box contained exactly these items, confirming their inclusion based on the attributes.
```
