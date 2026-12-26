---
name: multi-select-gb04-r07
description: |
  Gift Box Packing Skill
---

```markdown
# Gift Box Packing Skill

**Applicability:**
- **c (Birthday card):** Required when "Birthday occasion" is true (confirmed by trajectory R07 failure to include it).
- **a (Tea):** Required when "Birthday occasion" is true (untested possibility; included in R07 but not confirmed).
- **b (Cookies):** Required when "Birthday occasion" is true (untested possibility; included in R07 but not confirmed).
- **d (Tasting sample):** Required when "Birthday occasion" is true (untested possibility; included in R07 but not confirmed).
- **e (Decorative ribbon):** Required when "Birthday occasion" is true (untested possibility; included in R07 but not confirmed).
- **f (Extra cushioning pad):** Required when "Birthday occasion" is true (untested possibility; included in R07 but not confirmed).
- **y (Coaster):** Required when "Birthday occasion" is true (untested possibility; included in R07 but not confirmed).
- **x (Brand sticker):** Never required (not included in R07 or any other evidence).

**Packing and Sealing Procedure:**
1. **Pack items** based on order attributes:  
   - If "Birthday occasion" is true, include **c**, **a**, **b**, **d**, **e**, **f**, **y** (unconfirmed).  
   - If "Gift wrapping" is true, include **e** (unconfirmed).  
2. **Seal** the box after all required items are packed, ensuring exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of **a, b, d, e, f, y** when "Birthday occasion" is true is based on trajectory R07 but not confirmed by other evidence.  
- The requirement for **c** is confirmed, but other items may depend on additional attributes not tested here.  
- **x (Brand sticker)** is never required, but this is not confirmed by any evidence.
```
