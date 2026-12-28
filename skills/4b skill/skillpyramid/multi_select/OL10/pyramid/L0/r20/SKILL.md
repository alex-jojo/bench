---
name: multi-select-ol10-r20
description: |
  **Skill Output:**
---

**Skill Output:**  
The observations establish that the employee requires **Onboarding contact (b)**, **Relocation support (e)**, and **Training schedule (c)** based on the facts:  
- `support_requested = true` → **e** is required.  
- `cohort_training = true` → **c** is required.  
- `cross_city_move = false` and `normally_remote = false` → **f** (Remote access) and **x** (Referral award) are ruled out.  
- `company_equipment = false` → **d** (Equipment handover) is not required.  

**Tested possibility:**  
- **e (Relocation support)** is confirmed required by the employee’s request.  

**Untested possibility:**  
- **x (Referral award)** is not supported by the initial request or policy, but could be untested.  

**Alternative explanations:**  
- **a (Appointment)** may be untested, as the policy does not explicitly link "Appointment" to the employee’s onboarding needs.  
- **f (Remote access)** is ruled out by `normally_remote = false`.  

**Required sections:**  
- **b (Onboarding contact)**, **c (Training schedule)**, **e (Relocation support)**.  

The submission failed because **c** and **e** were not included, and **f** and **x** were added unnecessarily.
