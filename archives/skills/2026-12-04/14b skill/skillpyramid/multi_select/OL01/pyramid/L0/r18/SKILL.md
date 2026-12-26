---
name: multi-select-ol01-r18
description: |
  Provisional Skill: Section Inclusion Rules Based on Attributes
---

### Provisional Skill: Section Inclusion Rules Based on Attributes

**Observed Conditions (from work order T15):**  
- `cross_city_move`: true  
- `support_requested`: true  
- `company_equipment`: true  
- `normally_remote`: true  
- `cohort_training`: false  

**Inclusion Rules Established by Observations:**  
1. **Relocation Support Sections (e.g., section e):**  
   - Required when `cross_city_move` and `support_requested` are both **true**.  
   - Confirmed by successful inclusion of section e (relocation contact/deadline) in the draft.  

2. **Company Equipment Sections (e.g., section c):**  
   - Required when `company_equipment` is **true**.  
   - **Not included** in the draft (trajectory shows no section for equipment). This omission may have contributed to task failure.  

3. **Remote Work Setup Sections (e.g., section g):**  
   - Required when `normally_remote` is **true**.  
   - **Not included** in the draft. Another potential cause of failure.  

4. **Referral Code Sections (e.g., section x):**  
   - **Not required** unless explicitly tied to a policy condition (e.g., referral program).  
   - **Ruled out** as necessary: Adding section x (referral code) in this case was incorrect, as it caused the task to fail (extra section).  

**Untested Possibilities:**  
- Whether `benefit_name` (e.g., "museum pass") triggers a benefits section (not included in the draft).  
- Whether `training_session`/`training_date` (TR-8031, 2027-09-08) requires a training section (not included in the draft).  

**Unresolved Cases:**  
- The policy does not clarify whether `cohort_training` being **false** excludes training-related sections.  
- The exact conditions for including the referral code section (x) remain undefined.  

**Citations:**  
- Trajectory R18: Task failed due to inclusion of unneeded section x and omission of sections likely required by `company_equipment` and `normally_remote`.  
- Reward data: Section x earned 0 reward, confirming it was not required.  

**Conclusion:**  
Include sections for relocation support (when `cross_city_move` and `support_requested` are true), company equipment (when `company_equipment` is true), and remote setup (when `normally_remote` is true). Exclude referral code sections unless explicitly required. Verify policy for training and benefits sections.
