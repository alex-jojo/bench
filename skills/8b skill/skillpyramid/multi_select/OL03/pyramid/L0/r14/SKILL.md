---
name: multi-select-ol03-r14
description: |
  **Skill: Onboarding Section Selection Based on Employee Attributes** with mandatory appointment reuse
---

**Skill: Onboarding Section Selection Based on Employee Attributes**

**Supported Rules:**
1. **Relocation Support (e):** Required if `support_requested` is true.  
   - *Evidence:* The employee requested relocation support, so section `e` is included.  
   - *Unresolved:* No evidence rules out `e` in this case.

2. **Equipment Handover (d):** Required if `company_equipment` is true.  
   - *Evidence:* The company will issue equipment, so section `d` should be included.  
   - *Untested:* The trajectory omitted `d`, suggesting it may not be required under the policy, but this requires further validation.

3. **Appointment (a):** Always required for onboarding.  
   - *Evidence:* [reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]  

4. **Onboarding Contact (b):** Required if the employee is not remote.  
   - *Evidence:* `normally_remote` is false (works on-site), so `b` is included.  

**Excluded/Untested Possibilities:**
- **Training Schedule (c):** Added despite `cohort_training` being false. The policy does not explicitly link `c` to training attendance, leaving its inclusion unresolved.  
- **Remote Access (f):** Added despite `normally_remote` being false. The policy does not mandate `f` for on-site work, making its inclusion untested.  
- **Referral Award (x):** Added without evidence from the facts. The policy does not link `x` to relocation or equipment, making its inclusion speculative.  

**Outcome Insight:**  
The trajectory included unnecessary sections (`c`, `f`, `x`) and omitted `d`, leading to a failed task. This highlights the need to strictly adhere to fact-based rules (e.g., `d` for equipment) while excluding untested options.  

**Trajectory Reference:**  
- Step 1 (`a`) and Step 3 (`c`) were rewarded, but `c` may not align with `cohort_training` being false.  
- Step 6 (`x`) was rewarded, but its relevance remains unproven.  

**Conclusion:**  
The correct sections depend on explicit policy rules tied to the five facts. Unproven assumptions (e.g., `c`, `f`, `x`) risk invalidating the task, while required sections like `d` must be prioritized.
