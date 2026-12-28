---
name: multi-select-gb12-r10
description: |
  When to use multi-select-gb12-r10.
---

### Skill: Gift Packing for Birthday with Courier Delivery

**Applicability:**
- **a (Tea):** Always required.  
- **b (Cookies):** Always required.  
- **c (Birthday card):** Required when `birthday` is true.  
- **f (Extra cushioning pad):** Required when `courier` is true.  
- **d (Tasting sample):** Never required.  
- **e (Decorative ribbon):** Never required.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Never required.  

**Packing and Sealing Procedure:**  
1. [reuse skill: attribute-based-item-selection-and-sealing | when: checking order attributes | provides: item selection and sealing]  
2. Seal the box only after confirming the box contains exactly one unit of each required item and no others.  

**Unresolved Uncertainty:**  
- The inclusion of `c` (Birthday card) is confirmed when `birthday` is true, but the episode shows a failed attempt without `c`, indicating the box was incomplete.  
- The requirement for `f` (Extra cushioning pad) is tied to `courier` being true, but the episode’s success depends on including `c`, which was omitted.  
- No evidence directly links `d`, `e`, `x`, or `y` to any attributes, so their exclusion is preserved as a default.  

**Citation:**  
- **R10, step 4:** Sealed box missing `c` (Birthday card) despite `birthday` being true, leading to `task_success`: false.  
- **R10, steps 1–3:** Correctly packed `a`, `b`, and `f` (with `courier` true), but missing `c` (birthday card) caused failure.
