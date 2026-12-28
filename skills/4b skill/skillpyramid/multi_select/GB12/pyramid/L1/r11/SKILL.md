---
name: multi-select-gb12-r11
description: |
  When to use multi-select-gb12-r11.
---

### Skill: Gift Box Packing Rules for Profile-15

**Applicability:**
- **a (Tea):** Not required.  
- **b (Cookies):** Not required.  
- **c (Birthday card):** Required if `birthday` is true.  
- **d (Tasting sample):** Not required.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required if `first_order` and `member` are true.  
- **x (Brand sticker):** Required if `member` is true.  
- **y (Coaster):** Required if `gift_wrap` is true.  

**Packing and Sealing Procedure:**  
1. [reuse skill: attribute-based-item-selection-and-sealing | when: order attributes are evaluated | provides: item selection and sealing logic]  
2. Seal only after the box contains exactly one unit of each required item and no others.  

**Unresolved Uncertainty:**  
- **a (Tea):** Not required in this profile, but could be included if `gift_wrap` is true (untested possibility).  
- **d (Tasting sample):** May be required in some profiles but not in this one (evidence rules it out).  
- **b (Cookies):** No clear condition in this profile (evidence rules it out).  

**Key Evidence:**  
- In **R11**, the sealed box lacked `c`, `f`, and `x` despite `birthday`, `first_order`, and `member` being true, indicating these items are required.  
- Packing `a`, `b`, and `d` in R11 earned 0 points, confirming they are unneeded.  
- `e` and `y` were packed and scored 1, confirming they are required when `gift_wrap` is true.  
- `f` and `x` were not packed in R11 but are required due to `first_order` and `member` being true.  

**Note:** This skill applies to the specific profile in R11. Alternative conditions may exist for other profiles.
