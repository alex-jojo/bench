---
name: multi-select-gb03-r06
description: |
  Skill for gift box packing with conditional item inclusion based on order attributes
---

### Skill: Gift Box Packing with Conditional Item Inclusion

**Applicability Entries:**
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Required if `first_order` is true.  
- **d (Tasting sample):** Required if `first_order` is true.  
- **c (Birthday card):** Required only if `gift_wrap` is true **and** `birthday` is true.  

**Packing and Sealing Procedure:**  
1. Pack items **a**, **b**, and **d** if `first_order` is true.  
2. Pack **c** only if `gift_wrap` is true and `birthday` is true.  
3. [reuse skill: conditional-include-e-f | when: gift_wrap is true or courier is true | provides: e and f based on conditions]  
4. Seal the box only after confirming it contains exactly one unit of each required item and no others.  

**Unresolved Uncertainty:**  
- The inclusion of **x (Brand sticker)** and **y (Coaster)** depends on attributes not observed in this trajectory.  

**Cited Observations:**  
- Trajectory **R06**: Packed **a**, **b**, **d**, and **c**, but task_success was false, indicating the final box was incorrect.  
- The reward for **c** (0) suggests it was not required for this profile, aligning with `gift_wrap` being false.  

**Alternative Explanations:**  
- **a**, **b**, and **d** could be required for other attributes (e.g., `member` or `courier`), but this trajectory only confirms their inclusion under `first_order`.  
- **c** might require additional conditions (e.g., `member` being true) not tested here.
