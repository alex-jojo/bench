---
name: multi-select-gb04-r03
description: |
  Skill: Gift Box Packing Policy for Order Attributes
---

```markdown
### Skill: Gift Box Packing Policy for Order Attributes

**Applicability:**
- **a (Tea):** Always required.
- **b (Cookies):** Always required.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Not required in this case.
- **e (Decorative ribbon):** Not required in this case.
- **f (Extra cushioning pad):** Not required in this case.
- **x (Brand sticker):** Not required in this case.
- **y (Coaster):** Not required in this case.

**Packing and Sealing Procedure:**
1. **Pack `a` and `b`** regardless of other attributes.
2. **If `birthday` is true**, pack `c`.
3. **Do not pack** `d`, `e`, `f`, `x`, or `y` unless explicitly required by other attributes (not confirmed in this case).
4. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **Items `d`, `e`, `f`, `x`, and `y`** may be required in other order profiles not tested here. The evidence from this single episode does not confirm their inclusion conditions, so they remain untested possibilities. The current data only rules out their inclusion in this specific case.
```
