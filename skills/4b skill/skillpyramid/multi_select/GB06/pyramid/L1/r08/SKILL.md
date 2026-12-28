---
name: multi-select-gb06-r08
description: |
  When to use multi-select-gb06-r08.
---

### Skill: Gift Packing Policy for Profile-28

**Applicability:**
- **a (Tea):** Never required. No attribute in the order (birthday: false, member: false, first_order: true, gift_wrap: true, courier: true) directly links to this item.  
- **b (Cookies):** Required if `first_order` is true.  
- **c (Birthday card):** Never required. `birthday` is false.  
- **d (Tasting sample):** Untested possibility. Included in this attempt but not confirmed by success.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required if `gift_wrap` is true.  
- **x (Brand sticker):** Required if `courier` is true.  
- **y (Coaster):** Untested possibility. Not included in this attempt but not ruled out.  

**Packing and Sealing Procedure:**  
1. **[reuse skill: attribute-driven-packing | when: first_order is true | provides: packing based on attributes]**  
2. **[reuse skill: attribute-driven-packing | when: gift_wrap is true | provides: packing based on attributes]**  
3. **[reuse skill: attribute-driven-packing | when: courier is true | provides: packing based on attributes]**  
4. **Seal** the box only after confirming exactly one unit of each required item.  

**Unresolved Uncertainty:**  
- **d (Tasting sample)** and **y (Coaster)** may be conditionally required in other profiles but are untested here.  
- The inclusion of `d` in this attempt (with `gift_wrap: true`) may or may not be necessary, as the task failed.  
- `y` is not included in this attempt, but no evidence rules it out.  

**Evidence Cited:**  
- **R08:** Sealed box included `d`, `b`, `e`, `f` but failed, indicating missing `x` (courier: true) or other items.  
- **R08:** `gift_wrap: true` and `courier: true` suggest `e`, `f`, and `x` are required, but `x` was omitted.  
- **R08:** `first_order: true` implies `b` is required.
