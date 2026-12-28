---
name: multi-select-gb10-r12
description: |
  Skill: Gift Box Packing for Courier Delivery with No Birthday Occasion
---

```markdown
### Skill: Gift Box Packing for Courier Delivery with No Birthday Occasion

**Applicability:**
- **a (Tea):** Required when `courier` is true and `birthday` is false.
- **b (Cookies):** Required when `courier` is true and `birthday` is false.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **c (Birthday card):** Not required (birthday is false).
- **e (Decorative ribbon):** Not required (gift_wrap is false).
- **x (Brand sticker):** Unresolved; no evidence in this trajectory.
- **y (Coaster):** Unresolved; no evidence in this trajectory.

**Packing and Sealing Procedure:**
1. **Pack** `a`, `b`, and `f` if `courier` is true and `birthday` is false.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **x (Brand sticker)** and **y (Coaster)** are not included in this trajectory, but their inclusion depends on untested attributes (e.g., member status, first_order). Further trajectories are needed to confirm their rules.
- The inclusion of **a** and **b** is not definitively tied to any attribute in this single example, leaving room for alternative explanations (e.g., default items or store policy overrides).
```
