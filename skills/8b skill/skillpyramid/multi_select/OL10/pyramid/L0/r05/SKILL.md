---
name: multi-select-ol10-r05
description: |
  **Skill: Onboarding Section Selection Rules**
---

**Skill: Onboarding Section Selection Rules**  
**Supported Rules:**  
1. **Appointment (a)** is required for all onboarding processes.  
   - *Evidence:* Added in the trajectory and rewarded, aligning with the need for a welcome letter.  
2. **Training schedule (c)** is included if the employee requires any training, even if cohort training is explicitly denied.  
   - *Evidence:* Added despite `cohort_training` being false, suggesting the policy may allow for alternative training schedules.  
3. **Equipment handover (d)** is added when relocation support is requested, regardless of `company_equipment`.  
   - *Evidence:* Included despite `company_equipment` being false, indicating a possible dependency on `support_requested`.  

**Unresolved Alternatives:**  
- **Relocation support (e)**: Not added, but `support_requested` is true. The policy may require it only if `cross_city_move` is true, which it is not.  
- **Referral award (x)**: Added untested; no policy reference exists to justify its inclusion.  

**Excluded Possibility:**  
- **Remote access (f)**: Not added, but `normally_remote` is true. The policy may not mandate it unless specific conditions (e.g., equipment needs) apply.  

**Key Distinction:**  
The trajectory includes `d` (equipment handover) and `x` (referral award) despite ambiguous policy ties, while excluding `e` (relocation support) due to `cross_city_move` being false. This highlights the need to prioritize explicit dependencies (e.g., `support_requested` for `e`) over untested assumptions.  

**Trajectory Reference:**  
Steps 1–4 (sections `a`, `c`, `d`, `x`) and final submission (rewarded with `task_success`: true) validate these rules.
