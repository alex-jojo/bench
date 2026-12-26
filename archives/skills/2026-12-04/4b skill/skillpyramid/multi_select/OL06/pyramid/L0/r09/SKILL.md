---
name: multi-select-ol06-r09
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter must include sections **a, b, c, e, and f** based on the work order's attributes:  
- **cohort_training** (true) → **Section c** (training details).  
- **cross_city_move** (true) → **Section e** (relocation contact/deadline).  
- **support_requested** (true) → **Section e** (relocation support).  
- **normally_remote** (true) → **Section f** (access slot).  
- **contact_name/email** (provided in reference) → **Section b**.  
- **position/start_date** (provided in reference) → **Section a**.  

**Evidence for inclusion:**  
- **Section c** is required for cohort training (flag: `cohort_training = true`).  
- **Section e** is required for cross-city moves and relocation support (flags: `cross_city_move = true`, `support_requested = true`).  
- **Section f** is required for remote access (flag: `normally_remote = true`).  
- **Sections a and b** are always required for position/start_date and contact details, per the reference catalog.  

**Unresolved alternative:**  
Section **d** (handover_method/handover_date) is not included in the final draft, despite `cross_city_move = true`. This suggests **d is not required** in this case, though it could be tested in future instances.  

**Policy note:**  
The fixed policy excludes **d** here, as the final draft contains only the five sections with correct fields. No evidence supports **d** in this trajectory.
