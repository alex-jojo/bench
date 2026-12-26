---
name: multi-select-gb08-r10
description: |
  Gift-Packing Skill for Profile-17
---

### Gift-Packing Skill for Profile-17

#### Inclusion Conditions
- **Item `c` (Birthday card)**: Required when `birthday` is **true**.  
  - Observed in **R10**: The box lacked `c` despite `birthday: true`, leading to `task_success: false`. This confirms `c` is required for birthday orders.
- **Item `a` (Tea)**: Always required.  
  - Observed in **R10**: `a` was packed and rewarded (1 point), suggesting it is a mandatory item.
- **Item `b` (Cookies)**: Always required.  
  - Observed in **R10**: `b` was packed and rewarded (1 point), indicating it is a mandatory item.
- **Item `f` (Extra cushioning pad)**: Required when `courier` is **true**.  
  - Observed in **R10**: `f` was packed and rewarded (1 point) under `courier: true`. This aligns with the hypothesis that `f` is required for courier delivery.

#### Excluded Items
- **Item `d` (Tasting sample)**: Not required.  
  - Observed in **R10**: Packing `d` earned **0 points**, indicating it is unneeded in this context.
- **Item `e` (Decorative ribbon)**, **`x` (Brand sticker)**, **`y` (Coaster)**: No evidence of requirement.  
  - These items were not packed in **R10**, and no rewards were assigned for their absence.

#### Packing Procedure
1. Pack `a` (Tea) and `b` (Cookies) unconditionally.  
2. If `birthday: true`, pack `c` (Birthday card).  
3. If `courier: true`, pack `f` (Extra cushioning pad).  
4. Seal the box only when all required items (`a`, `b`, `c` [if applicable], `f` [if applicable]) are present **once** and no extras are included.

#### Uncertainty
- **Item `f` (Extra cushioning pad)**: While `f` was packed in **R10** under `courier: true`, the task still failed due to missing `c`. This suggests `f` might not be sufficient on its own and does not confirm its requirement for courier delivery. Further evidence is needed to rule out other conditions (e.g., `first_order`, `gift_wrap`).
- **Alternative explanations**: Could `a` and `b` be conditional on `first_order` or `member`? No evidence in **R10** supports this. The current data only confirms their inclusion in this profile.
