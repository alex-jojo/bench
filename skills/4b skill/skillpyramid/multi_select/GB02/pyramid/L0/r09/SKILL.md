---
name: multi-select-gb02-r09
description: |
  Skill: Gift Box Packing for Birthday and Gift Wrap Orders
---

```markdown
### Skill: Gift Box Packing for Birthday and Gift Wrap Orders

**Applicability:**
- **c**: Required when `birthday` is true (confirmed in R09).
- **e**: Required when `gift_wrap` is true (confirmed in R09).
- **f**: Required when `gift_wrap` is true (confirmed in R09).
- **a** and **b**: Included in successful boxes when `gift_wrap` is true, but no attribute directly links them to the order attributes (untested possibility).
- **d**, **x**, **y**: Not included in successful boxes under current conditions (evidence rules them out).

**Packing and Sealing Procedure:**
1. **Pack** `c` (Birthday card) if `birthday` is true.
2. **Pack** `e` (Decorative ribbon) and `f` (Extra cushioning pad) if `gift_wrap` is true.
3. **Pack** `a` (Tea) and `b` (Cookies) when `gift_wrap` is true, though their inclusion is not explicitly tied to attributes (unresolved).
4. **Seal** the box only when it contains exactly one unit of each required item and no extras.

**Unresolved Uncertainty:**
- **a** and **b** may be required under other conditions not tested in this trajectory (e.g., `member` or `courier` attributes). 
- **d**, **x**, **y** could be required in different scenarios (e.g., `member` or `first_order` true), but are excluded here due to current order attributes.

**Citation:**
- **R09** confirms inclusion of `c`, `e`, `f`, `a`, and `b` under `birthday` and `gift_wrap` true. 
- No evidence supports `d`, `x`, or `y` in this profile. 
- **a** and **b** are untested for attribute-based rules.
```
