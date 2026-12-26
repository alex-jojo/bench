---
name: multi-select-ol02-r06
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**
1. **Relocation Support (Section e) is required when `support_requested` is true.**  
   - Observed in this case: The employee requested relocation support (`support_requested = true`).  
   - The draft **did not include** section `e`, which likely caused task failure.  
   - **Evidence:** This is a direct policy trigger (relocation support requested → include section e).

2. **Remote Access (Section f) is required when `normally_remote` is true.**  
   - Observed: The employee usually works remotely (`normally_remote = true`).  
   - The draft **did not include** section `f`, contributing to task failure.  
   - **Evidence:** Remote access is explicitly tied to remote work status in the policy.

3. **Equipment Handover (Section d) is not required when `company_equipment` is false.**  
   - Observed: No equipment is issued (`company_equipment = false`).  
   - Section `d` was **inappropriately added** here, earning a reward but violating the policy.  
   - **Evidence:** The policy explicitly links equipment handover to equipment issuance.

4. **Anniversary Benefit (Section y) and Referral Award (Section x) are not required** in this context.  
   - These were added but **not rewarded**, indicating they are irrelevant to the facts.  
   - **Unresolved Alternative:** The policy may require these under other conditions (e.g., tenure or referrals), but no such facts exist here.

5. **Appointment (Section a) and Onboarding Contact (Section b) may be required** by default or for all onboarding.  
   - Section `a` was rewarded, while `b` was not. This suggests `a` is required, but `b` may be optional or context-dependent.  
   - **Unresolved Alternative:** The policy may require `b` for certain roles or workflows not specified in the facts.

**Untested Possibilities:**  
- Whether `b` (Onboarding Contact) is required for all onboarding tasks or only under specific conditions (e.g., cross-city moves).  
- Whether `c` (Training Schedule) is required when `cohort_training = false` (not applicable here).  

**Excluded Possibilities:**  
- Sections `d`, `x`, and `y` are **not required** under the observed facts.  
- The inclusion of `a` and `b` does not guarantee their necessity in all cases (e.g., `b` may not be required for remote-only roles).  

**Conclusion:**  
Include **e** (Relocation Support) and **f** (Remote Access) when their respective facts are true. Exclude **d**, **x**, and **y** in this context. Verify if `a` and `b` are universally required or context-dependent.  

**Trajectory Citations:**  
- Step 3: Adding `d` earned a reward despite `company_equipment = false` (contradicts policy).  
- Outcome: Task failure due to missing `e` and `f`.
