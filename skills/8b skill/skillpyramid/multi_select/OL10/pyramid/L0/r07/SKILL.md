---
name: multi-select-ol10-r07
description: |
  **Provisional Skill: Relocation Support Section (e) Requirement**
---

**Provisional Skill: Relocation Support Section (e) Requirement**  
When an employee is moving from another city (`cross_city_move = true`) and has requested relocation support (`support_requested = true`), the **"Relocation support" section (e)** must be included. This is evidenced by the trajectory's failure to include `e` despite these conditions, leading to a false task success.  

**Observations:**  
- The initial request explicitly states `cross_city_move = true` and `support_requested = true`, which directly trigger the need for `e`.  
- The trajectory added `x` (Referral award) instead, which is unrelated to relocation and unsupported by the facts.  
- The policy allows sections to depend on one or two facts, but `e` is explicitly tied to relocation scenarios.  

**Unresolved Alternatives:**  
- **Untested Possibility:** Could `x` (Referral award) be applicable in cases where relocation support is requested? The evidence does not support this, as the policy does not link referrals to relocation.  
- **Excluded Option:** `e` was omitted in the trajectory, which likely caused the task failure, as it is the only section explicitly tied to the stated conditions.  

**Rule Applicability:**  
- **Always Apply:** If `cross_city_move = true` and `support_requested = true`, `e` is required.  
- **Never Apply:** `x` is not required unless explicitly tied to referrals (not stated here).  
- **Dependent:** Other sections (e.g., `a`, `d`) may apply based on additional factors, but `e` is definitively required here.  

**Trajectory Evidence:**  
- Step 1: Added `a` (Appointment) — valid for onboarding.  
- Step 2: Added `d` (Equipment handover) — contradicts `company_equipment = false`, but was rewarded.  
- Step 3: Added `x` (Referral award) — unsupported by facts.  
- Step 4: Submitted without `e`, resulting in `task_success = false`.  

This skill highlights the necessity of `e` for relocation scenarios, while cautioning against untested additions like `x`.
