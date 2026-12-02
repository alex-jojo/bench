---
name: multi-select-gb08-r09
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules
- **c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: Trajectory R09's box included `c` when `birthday` was true.  
- **e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
  *Evidence*: Trajectory R09's box included `e` when `gift_wrap` was true.  
- **d (Tasting sample)**: Required **if** `gift_wrap` is true.  
  *Evidence*: Trajectory R09's box included `d` when `gift_wrap` was true.  
- **f (Extra cushioning pad)**: Required **if** `courier` is true.  
  *Evidence*: Trajectory R09's box included `f` when `courier` was true.  
- **a (Tea)** and **b (Cookies)**: **Not required** in this case (but conditions are unresolved).  
  *Evidence*: Trajectory R09's box included `a` and `b`, but task_success was false, suggesting they were unnecessary.  

#### Packing and Sealing Procedure
1. Pack **c**, **e**, **d**, and **f** if their respective conditions (`birthday`, `gift_wrap`, `courier`) are true.  
2. Avoid packing **a** and **b** unless additional attributes (e.g., `member`, `first_order`) are explicitly tied to them.  
3. Seal the box **only** after confirming it contains exactly the required items (no extras).  

#### Unresolved Uncertainty
- **a (Tea)** and **b (Cookies)**: Their inclusion conditions are not determined by the provided trajectory. They may depend on other attributes (e.g., `member`, `first_order`) not tested here.  
- **y (Coaster)** and **x (Brand sticker)**: No evidence in R09 to determine their inclusion rules.  

#### Key Constraints
- **Task Success Failure in R09**: The box included `a` and `b` (unneeded items) despite meeting the conditions for `c`, `e`, `d`, and `f`. This confirms that **extras invalidate task success**.  
- **No Overriding Rules**: The policy allows items to depend on up to two attributes, but this trajectory does not test combinations beyond single-attribute triggers.  

Cite: Trajectory R09 (steps 1–7, outcome).
