---
name: multi-select-ol08-r18
description: |
  **Skill: Onboarding Section Selection Based on Employee Attributes**
---

**Skill: Onboarding Section Selection Based on Employee Attributes**  
**Supported Rules:**  
1. **Relocation Support (e)** is required if `support_requested` is true.  
   - *Evidence:* The employee requested relocation support.  
2. **Equipment Handover (d)** is required if `company_equipment` is true.  
   - *Evidence:* The company will issue equipment.  
3. **Remote Access (f)** is required if `normally_remote` is true.  
   - *Evidence:* The employee usually works remotely.  
4. **Appointment (a)** is always included as a standard onboarding step.  

**Unresolved Alternatives:**  
- **Referral Award (x)** and **Anniversary Benefit (y)** were added despite no evidence linking them to the facts. These may depend on untested policies (e.g., referral status or tenure), which are not addressed in the provided data.  

**Excluded Options:**  
- **Training Schedule (c)** is excluded because `cohort_training` is false.  
- **Onboarding Contact (b)** is not explicitly required by the facts, though it might depend on untested policies.  

**Key Takeaway:**  
The trajectory rewards sections tied to explicit facts (e, d, f, a) but includes unverified sections (x, y). Future tasks should prioritize fact-based rules and avoid assumptions about unmentioned policies.
