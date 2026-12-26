---
name: multi-select-gb09-r14
description: |
  Skill: Gift Packing for Profile-15
---

```markdown
### Skill: Gift Packing for Profile-15

**Applicability:**
- **a (Tea):** Required when `member` is true.
- **b (Cookies):** Required when `first_order` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Required when `gift_wrap` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Never required.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. Pack items based on the above conditions.
2. Seal the box only after all required items are included (exactly one unit of each required item, no extras).

**Unresolved Uncertainties:**
- The inclusion of **d (Tasting sample)** could also depend on `birthday` or `first_order`, though `gift_wrap` is the primary attribute in this case.
- **a (Tea)** might also be required due to `first_order` or `member` in combination, but the evidence only confirms `member` as the trigger.
- **b (Cookies)** could be influenced by `member` or `first_order` alone, but the evidence links it to `first_order`.

**Cited Evidence:**
- **R14 (Step 1-6):** Items `c`, `b`, `e`, `a`, `d` were packed and sealed successfully under `birthday: true`, `member: true`, `first_order: true`, `gift_wrap: true`.
- **R14 (Step 7):** Sealing confirmed the box contained exactly the required items, with no extras.
```
