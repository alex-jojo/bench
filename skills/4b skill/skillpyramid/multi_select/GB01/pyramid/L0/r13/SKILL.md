---
name: multi-select-gb01-r13
description: |
  Skill: Gift Box Packing Policy for Profile-30
---

```markdown
### Skill: Gift Box Packing Policy for Profile-30

**Applicability:**
- **b (Cookies):** Required when `first_order` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required when `courier` is true.  
- **x (Brand sticker):** Required when `member` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **a (Tea), d (Tasting sample), y (Coaster):** Unresolved; packed in this trajectory but not explicitly tied to attributes.  

**Packing and Sealing Procedure:**
1. **Pack** `b`, `e`, `f`, `x` based on `first_order`, `gift_wrap`, `courier`, and `member` attributes.  
2. **Do not pack** `c` if `birthday` is false.  
3. **Avoid packing** `a`, `d`, or `y` unless explicitly required by untested conditions.  
4. **Seal** when the box contains exactly one unit of each required item (as per attributes) and no others.  

**Unresolved Uncertainty:**
- **a (Tea):** Packed in this trajectory but not tied to any attribute. May be an untested possibility.  
- **d (Tasting sample):** Packed in this trajectory but not tied to any attribute. May be an untested possibility.  
- **y (Coaster):** Never packed in this trajectory and not tied to any attribute.  

**Citations:**
- Trajectory `R13` (step 1–6): Packed `b`, `d`, `x`, `e`, `f`, `a` under `first_order`=true, `gift_wrap`=true, `member`=true, `courier`=true.  
- Task success was false, indicating potential untested conditions (e.g., `a`, `d`, `y`).  
```
