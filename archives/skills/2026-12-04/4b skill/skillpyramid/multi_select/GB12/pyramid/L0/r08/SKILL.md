---
name: multi-select-gb12-r08
description: |
  Skill: Gift Packing for Profile-22
---

```markdown
### Skill: Gift Packing for Profile-22

**Applicability:**
- **a (Tea):** Required if `member` is true and `first_order` is true.  
- **b (Cookies):** Required if `member` is true and `first_order` is true.  
- **d (Tasting sample):** Required if `courier` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true.  
- **c (Birthday card):** Never required (birthday is false in this profile).  
- **e (Decorative ribbon):** Untested; not included in this profile.  
- **x (Brand sticker):** Untested; not included in this profile.  
- **y (Coaster):** Untested; not included in this profile.  

**Packing and Sealing Procedure:**  
1. Pack items `a`, `b`, `d`, and `f` based on the profile attributes.  
2. Seal the box only after all required items are packed (exactly one unit of each).  

**Unresolved Uncertainty:**  
- Items **e**, **x**, and **y** may have conditions not tested in this profile.  
- The inclusion of **a** and **b** depends on `member` and `first_order`, but no evidence rules out alternative factors (e.g., `gift_wrap`).  
- **d** and **f** are tied to `courier`, but no evidence confirms exclusivity to this attribute.  
```
