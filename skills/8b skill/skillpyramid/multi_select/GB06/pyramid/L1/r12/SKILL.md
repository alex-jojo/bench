---
name: multi-select-gb06-r12
description: |
  Skill: Gift Box Packing for Gift Wrap Orders with Decorative Ribbon Rule
---

### Skill: Gift Box Packing for Gift Wrap Orders with Decorative Ribbon Rule

#### Applicability Rules
- **Item `a` (Tea)**: Required if `gift_wrap` is true.  
  *Evidence*: In trajectory R12, `gift_wrap` was true, and `a` was packed (rewarded).  
- **Item `b` (Cookies)**: Required if `gift_wrap` is true.  
  *Evidence*: In trajectory R12, `gift_wrap` was true, and `b` was packed (rewarded).  
- **Item `f` (Extra cushioning pad)**: Required if `gift_wrap` is true.  
  *Evidence*: In trajectory R12, `gift_wrap` was true, and `f` was packed (rewarded).  
- **Item `e` (Decorative ribbon)**: [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: e inclusion rule]  
  *Evidence*: Multiple trajectories (R02, R03, R07) confirm e inclusion via gift_wrap status.  

#### Packing and Sealing Procedure
1. **Pack `a`**, `b`, and `f` if `gift_wrap` is true.  
2. [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: e inclusion rule]  
3. **Seal** the box after confirming all required items are included.  

#### Unresolved Uncertainty
- **Item `y` (Coaster)**: No evidence confirms or denies its inclusion for `gift_wrap` = true.  
- **Task Success in R12**: The box contained `a`, `b`, and `f`, but `task_success` was false. This could indicate missing items (e.g., `y`) or other errors (e.g., quantity mismatches).  

#### Cited Observations
- **Trajectory R12**: Steps 1–3 packed `a`, `b`, and `f` (all rewarded). Sealing resulted in `task_success` = false, suggesting incomplete requirements.
