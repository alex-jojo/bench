---
name: multi-select-ol01-r15
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules from Observations (R15):**  
- **`cross_city_move = true`** correlates with inclusion of **`x` (Referral award)** and **`y` (Anniversary benefit)**.  
- **`support_requested = false`** rules out **`e` (Relocation support)**.  
- **`company_equipment = false`** rules out **`d` (Equipment handover)**.  
- **`cohort_training = true`** does **not** require **`c` (Training schedule)** in this case (untested possibility).  

**Unresolved Alternatives:**  
- The inclusion of **`f` (Remote access)** and **`a` (Appointment)** may depend on factors not explicitly tied to the given facts (e.g., start date or training logistics).  
- **`x` and `y`** could be triggered by other unobserved conditions (e.g., company-wide policies for cross-city hires), not just **`cross_city_move`**.  

**Caveats:**  
- A single example cannot confirm **always/never** rules.  
- **`c` (Training schedule)** and **`b` (Onboarding contact)** were not tested here and may apply under different conditions.  

**Observation Evidence:**  
- **`x` and `y`** added when **`cross_city_move = true`** (R15).  
- **`e` and `d`** excluded due to **`support_requested = false`** and **`company_equipment = false`**.
