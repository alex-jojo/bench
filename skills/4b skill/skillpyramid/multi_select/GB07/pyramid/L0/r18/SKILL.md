---
name: multi-select-gb07-r18
description: |
  Skill: Gift Box Packing Rules for Profile-23
---

```markdown
### Skill: Gift Box Packing Rules for Profile-23

**Applicability:**
- **a (Tea):** Required if `first_order` is true and `member` is true.  
- **b (Cookies):** Required if `first_order` is true and `member` is true.  
- **c (Birthday card):** Required if `birthday` is true.  
- **f (Extra cushioning pad):** Required if `first_order` is true and `member` is true.  

**Packing and Sealing Procedure:**  
1. Pack items **a, b, c, f** based on the order attributes.  
2. Seal the box only after all required items are packed (no extras).  

**Unresolved Uncertainty:**  
- Items **d (Tasting sample)**, **e (Decorative ribbon)**, **x (Brand sticker)**, and **y (Coaster)** are not included in the sealed box. Their inclusion depends on untested conditions (e.g., `courier` or `gift_wrap` attributes).  
- The policy may require **e** for courier delivery, but this is unconfirmed.  
- **x** might be required for members, but it was not packed in this case.  

**Evidence Cited:**  
- **R18:** The sealed box contains **a, b, c, f** when `birthday: true`, `member: true`, `first_order: true`, and `gift_wrap: false`.  
- **R18:** No items **d, e, x, y** were packed, ruling out their inclusion under these attributes.  
```
