---
name: multi-select-ol10-r15
description: |
  Provisional Skill: Onboarding Section Selection for Remote Employees with Relocation Support
---

### Provisional Skill: Onboarding Section Selection for Remote Employees with Relocation Support

**Supported Rules:**  
1. **Appointment (a)** is always required for onboarding work orders.  
   - *Evidence:* Added in the first step and rewarded (reward=1).  
   - *Unresolved:* No explicit policy rule was cited, but the reward confirms its necessity.  

2. **Referral Award (x)** is required when the employee has requested relocation support (`support_requested = true`) and is not moving cities (`cross_city_move = false`).  
   - *Evidence:* Added in the second step (reward=1) and confirmed by the successful outcome.  
   - *Unresolved:* The policy logic for `x` is not explicitly tied to the facts, but the example’s success validates its inclusion.  

3. **Anniversary Benefit (y)** is required for employees starting on or after 2027-09-06 (assumed from the date in the initial request).  
   - *Evidence:* Added in the third step (reward=1) and confirmed by the successful outcome.  
   - *Unresolved:* The policy rule for `y` is not explicitly stated, but the example’s success supports its inclusion.  

**Excluded Possibilities:**  
- **Relocation Support (e)** is not required when the employee is not moving cities (`cross_city_move = false`), despite requesting support.  
  - *Evidence:* Not added in the example, and the outcome confirms no penalty for its absence.  
- **Remote Access (f)** is not required when the employee is already working remotely (`normally_remote = true`).  
  - *Evidence:* Not added in the example, and the outcome confirms no penalty for its absence.  

**Unresolved Alternatives:**  
- The inclusion of `x` and `y` may depend on unobserved policies (e.g., company-specific rules for referral awards or anniversary benefits).  
- The absence of `e` and `f` could reflect untested policies or edge cases not covered by the example.  

**Applicability:**  
This skill applies to cases where the employee is staying in the same city, has requested relocation support, works remotely, and attends training. It does not establish a general rule for all scenarios.
