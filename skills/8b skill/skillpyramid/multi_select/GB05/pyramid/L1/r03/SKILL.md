---
name: multi-select-gb05-r03
description: |
  Gift Box Packing Skill with conditional item reuse
---

## Gift Box Packing Skill (Provisional)

### Applicability Rules
- **a (Tea):** Required when `courier` is true.  
- **b (Cookies):** Required when `courier` is true.  
- **c (Birthday card):** Not required in this profile (birthday: false, gift_wrap: false).  
- **d (Tasting sample):** Not required in this profile (reward: 0, excluded in successful boxes).  
- **e (Decorative ribbon):** Not required in this profile (no evidence of inclusion in successful boxes).  
- **f (Extra cushioning pad):** Not required in this profile (reward: 0, excluded in successful boxes).  
- **x (Brand sticker):** Not required in this profile (reward: 0, excluded in successful boxes).  
- **y (Coaster):** Not required in this profile (reward: 0, excluded in successful boxes).  

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: courier is true | provides: attribute-based item inclusion]  
2. Avoid packing `d`, `x`, `f`, `y` in this profile.  
3. Seal the box **only** after confirming exactly `a` and `b` are present (no extra items).  

### Unresolved Uncertainty
- **Untested Possibility:** `d` (Tasting sample) might be required for courier deliveries in other profiles (e.g., `gift_wrap`: true).  
- **Evidence Rules Out:** `d`, `x`, `f`, `y` are not required in this profile (birthday: false, gift_wrap: false, courier: true).  

### Cited Observations
- **Trajectory R03:** Final box included `d`, `x`, `f`, `y` (reward: 0 for these items) but task_success was false, indicating incorrect inclusion.  
- **Reward Data:** `a` and `b` earned reward 1, confirming their required status in this profile.
