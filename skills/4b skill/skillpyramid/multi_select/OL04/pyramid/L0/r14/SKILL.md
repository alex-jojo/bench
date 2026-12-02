---
name: multi-select-ol04-r14
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Cohort Training (cohort_training = true):** Section `c` (training details) is required.  
   - Evidence: The work order flags `cohort_training` as true, and section `c` was included in the final draft with correct fields (`training_session`, `training_date`).  

2. **Relocation Support (support_requested = true):** Section `e` (relocation details) is required.  
   - Evidence: The work order flags `support_requested` as true, and section `e` was included with correct fields (`relocation_contact`, `relocation_deadline`).  

3. **Normally Remote (normally_remote = true):** Section `f` (access slot) is required.  
   - Evidence: The work order flags `normally_remote` as true, and section `f` was included with correct fields (`access_slot`).  

4. **Company Equipment (company_equipment = false):** Section `d` (company equipment) is **not required**.  
   - Evidence: The work order flags `company_equipment` as false, and section `d` was **omitted** from the final draft.  

**Unresolved Alternatives:**  
- **Section `d` (company equipment):** While the flags indicate `company_equipment` is false, the reference sheet includes this section. However, the trajectory shows it was not added, suggesting it is not required in this context.  
- **Section `x` (referral code):** Included in the draft with correct fields (`referral_code`), but the reference sheet explicitly lists it as a required section. This aligns with the policy that all sections are included if they apply, even if fields are optional.  

**Applicability:**  
- Sections `a`, `b`, `c`, `e`, `f`, and `x` are required based on the flags and reference data.  
- Section `d` is excluded due to `company_equipment` being false, despite the reference sheet including it.  

**Untested Possibility:**  
- Whether **section `g`** (unspecified in the reference sheet) might be required under unlisted attributes. The trajectory does not include it, so its necessity remains unresolved.  

**Key Evidence:**  
- The final draft includes sections `a`, `b`, `c`, `e`, `f`, and `x`, matching the flags and reference data.  
- Section `d` is omitted, aligning with `company_equipment` being false.  
- The task failure (`task_success = false`) may stem from an uncorrected field in section `x` (though its value matches the reference).
