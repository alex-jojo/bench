---
name: multi-select-gb04-r05
description: |
  Skill: Gift Box Packing Rules for Profile-27
---

```markdown
### Skill: Gift Box Packing Rules for Profile-27

**Applicability:**
- **a (Tea):** Required when `member` is true.
- **b (Cookies):** Required when `member` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Never required.
- **e (Decorative ribbon):** Never required.
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.
- **x (Brand sticker):** Never required.
- **y (Coaster):** Never required.

**Packing and Sealing Procedure:**
1. **Pack** items based on the order attributes:
   - If `birthday` is true, include **c**.
   - If `gift_wrap` is true, include **f**.
   - If `member` is true, include **a** and **b**.
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of **a** and **b** depends on `member` being true, but this rule may not hold for other profiles with different attributes. Further evidence is needed to confirm if `member` is the sole determinant for these items. 
- The absence of **d**, **e**, **x**, and **y** in the successful box does not definitively rule out their inclusion in other scenarios, as the policy allows for up to two attributes to determine inclusion.
```
