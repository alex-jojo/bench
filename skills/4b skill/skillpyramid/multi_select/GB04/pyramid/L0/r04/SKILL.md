---
name: multi-select-gb04-r04
description: |
  Skill: Gift Box Packing Policy for Profile-24
---

```markdown
### Skill: Gift Box Packing Policy for Profile-24

**Applicability:**
- **a (Tea):** Required if `gift_wrap` is true.
- **b (Cookies):** Required if `gift_wrap` is true.
- **f (Extra cushioning pad):** Required if `courier` is true.
- **c (Birthday card):** Not required (birthday is false).
- **d (Tasting sample):** Not required (no attribute rules it in).
- **e (Decorative ribbon):** Unresolved (not included in successful box; may depend on untested attributes).
- **x (Brand sticker):** Not required (member is false).
- **y (Coaster):** Not required (no attribute rules it in).

**Packing and Sealing Procedure:**
1. **Pack** items `a`, `b`, and `f` if `gift_wrap` and `courier` are true.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **e (Decorative ribbon):** Not included in the successful box, but its inclusion might depend on untested attributes (e.g., `birthday` or `member`). No evidence rules it out definitively.

**Evidence Cited:**
- **R04:** Successful box contains `a`, `b`, `f` with `gift_wrap` and `courier` true. Other items not included, confirming their exclusion under current attributes.
```
