---
name: multi-select-gb11-r09
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill

#### Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
  *Observation*: In trajectory R09, `birthday` was true, but the box lacked item `c`. The task failed, suggesting the absence of `c` violated the policy.  
- **e (Decorative ribbon)**: Likely required for `gift_wrap` (true in R09).  
  *Observation*: `e` was packed in R09, but the task still failed, implying other missing items (e.g., `c`) may override this.  
- **b (Cookies)**: May be required for `first_order` (true in R09).  
  *Observation*: `b` was packed, but no evidence confirms its necessity solely from this case.  
- **x (Brand sticker)**: Not required when `member` is false (as in R09).  
  *Observation*: `x` was packed but did not contribute to task success, suggesting it is unneeded here.  
- **a (Tea), d (Tasting sample), f (Extra cushioning pad), y (Coaster)**: No evidence of inclusion conditions in this case.  

#### Procedure
1. Pack **c (Birthday card)** if `birthday` is true.  
2. Pack **e (Decorative ribbon)** if `gift_wrap` is true.  
3. Avoid packing **x (Brand sticker)** when `member` is false.  
4. Seal the box only when all required items (per above) are included **once** and no extras.  

#### Uncertainties
- **Unresolved**: Whether `b (Cookies)` is tied to `first_order` or other attributes.  
- **Untested**: Whether `d (Tasting sample)` or `a (Tea)` are conditionally required for other attribute combinations.  
- **Conflict**: The presence of `e` in R09 did not ensure success, implying additional rules may apply.  

#### Cited Evidence
- Trajectory R09 (steps 1–5): Task failed despite packing `x`, `b`, `e`, `d`, `a` but missing `c`.  
- Reward data: No points awarded for sealing, indicating the box did not meet the required composition.
