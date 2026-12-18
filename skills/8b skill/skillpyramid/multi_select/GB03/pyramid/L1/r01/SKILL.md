---
name: multi-select-gb03-r01
description: |
  Skill: Gift Box Packing Rules for Birthday Orders with Conditional Inclusions
---

### Skill: Gift Box Packing Rules for Birthday Orders with Conditional Inclusions

#### Applicability Rules
- **a (Tea):** Required when `birthday` is true.  
- **b (Cookies):** Required when `birthday` is true.  
- **c (Birthday card):** Required when `birthday` is true.  
- **d (Tasting sample):** Never required.  
- **x (Brand sticker):** Never required.  
- **y (Coaster):** Never required.  

#### Packing and Sealing Procedure
1. **Pack items a, b, and c** if `birthday` is true.  
2. [reuse skill: conditional-include-e-f | when: gift_wrap is true or courier is true | provides: e and f based on attributes]  
3. **Seal the box** only after confirming the box contains exactly a, b, c, e (if gift_wrap is true), and f (if courier is true).  

#### Unresolved Uncertainty
- **Untested possibility:** Could `gift_wrap` influence inclusion of items like y (coaster)?  
- **Evidence rules out:** The inclusion of d, y in R01 (task_success: false) confirms these items are **never required** when `birthday` is true and `gift_wrap` is false.  

#### Cited Evidence
- **Trajectory R01:** The final box included d, y despite `gift_wrap` being false, which aligns with their exclusion in the skill.  
- **Reward analysis:** Rewards for d, y were 0, indicating they were **unneeded** in this context.  

This skill applies to orders where `birthday` is true. Alternative explanations (e.g., `gift_wrap` requiring y) remain untested.
