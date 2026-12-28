---
name: multi-select-gb01-r17
description: |
  Skill: Gift Box Packing for Birthday with Gift Wrap
---

```markdown
### Skill: Gift Box Packing for Birthday with Gift Wrap

**Applicability:**
- **a (Tea):** Required when `birthday` is true.
- **b (Cookies):** Required when `birthday` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, `c` if `birthday` is true.
2. **Pack** items `e`, `f` if `gift_wrap` is true.
3. **Seal** the box only after all required items are packed (exactly one unit of each required item, no extras).

**Unresolved Uncertainty:**
- **d (Tasting sample):** Not included in the successful attempt. No evidence to determine if it is required under any attributes.
- **x (Brand sticker):** Not included in the successful attempt. No evidence to determine its inclusion conditions.
- **y (Coaster):** Not included in the successful attempt. No evidence to determine its inclusion conditions.

**Evidence Cited:**
- **R17 (Trajectory ID):** The successful attempt includes `c`, `f`, `b`, `a`, `e` when `birthday` is true and `gift_wrap` is true. Other items are not packed, indicating they are not required under these conditions.
```
