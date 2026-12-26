---
name: multi-select-ol02-r20
description: |
  Skill: Onboarding Section Selection Based on Employee Attributes
---

### Skill: Onboarding Section Selection Based on Employee Attributes

**Supported Rules and Evidence:**
1. **Relocation Support (Section e):**  
   - **Included** when `support_requested` is true (employee requested relocation support).  
   - **Observation:** Section `e` was added in trajectory R20 (step 4), rewarded (0 points but valid inclusion).  
   - **Exclusion of Unrelated Sections:** Sections `x` (Referral award) and `y` (Anniversary benefit) were **untested** and **ruled out** as they depend on unrelated attributes (referrals, anniversaries) not mentioned in the request.

2. **Equipment Handover (Section d):**  
   - **Included** when `company_equipment` is true (equipment issued).  
   - **Observation:** Section `d` was added in R20 (step 3), rewarded (0 points but valid inclusion).  

3. **Remote Access (Section f):**  
   - **Included** when `normally_remote` is true (remote work).  
   - **Observation:** Section `f` was added in R20 (step 5), rewarded (1 point).  

4. **Training Schedule (Section c):**  
   - **Required** when `cohort_training` is true (employee attends training).  
   - **Observation:** Section `c` was **omitted** in R20, leading to task failure. The assistant added `a` (Appointment) instead, which may be **unrelated** to training.  

5. **Appointment (Section a) and Onboarding Contact (Section b):**  
   - **Included** as generic onboarding steps, but **no explicit policy** links them to the given facts. Their inclusion was rewarded but **not definitively required** by the evidence.  

**Unresolved Cases:**  
- **Section c (Training schedule):** The policy requires it for `cohort_training`, but the assistant failed to add it. This omission caused task failure.  
- **Sections a and b:** Their inclusion is plausible but not strictly mandated by the facts, leading to potential over-selection.  

**Conclusion:**  
- **Required Sections:** `c` (Training schedule), `d`, `e`, `f`.  
- **Excluded Sections:** `x`, `y` (no evidence).  
- **Unresolved:** Whether `a` and `b` are always required or optional.  

**Citations:**  
- Trajectory R20: Steps 3–5 (sections `d`, `e`, `f` added), step 7 (submission failed due to extra sections `x`, `y`).  
- Policy: Sections depend on facts like `cohort_training`, `company_equipment`, `support_requested`, `normally_remote`.
