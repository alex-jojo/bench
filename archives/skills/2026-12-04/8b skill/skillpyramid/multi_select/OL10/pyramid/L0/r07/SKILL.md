---
name: multi-select-ol10-r07
description: |
  Provisional Skill: Section Inclusion Rules Based on Employee Attributes
---

### Provisional Skill: Section Inclusion Rules Based on Employee Attributes

**Supported Rules**  
1. **Section "a" (Position & Start Date)**: Always required.  
   - *Evidence*: Included in all successful attempts (steps 1, 5). The position and start date are explicitly provided in the reference data, and the employee's attributes (e.g., normally_remote: true) do not override this requirement.  

2. **Section "b" (Contact Name & Email)**: Always required.  
   - *Evidence*: Included in step 2. The contact details are critical for onboarding, regardless of relocation or remote status.  

3. **Section "e" (Relocation Contact & Deadline)**: Required if **cross_city_move** or **support_requested** is true.  
   - *Evidence*: Included in step 3. Both flags are true in the work order, aligning with the inclusion of this section.  

4. **Section "f" (Access Slot)**: Required if **normally_remote** is true.  
   - *Evidence*: Included in step 4. The employee is marked as normally_remote: true, and the access slot is explicitly provided in the reference.  

**Unresolved Alternatives**  
- **Section "c" or "d"**: Not included in the draft. The policy allows for sections to be required based on at most two attributes, but the trajectory does not clarify whether these sections depend on other flags (e.g., company_equipment: false or cohort_training: false).  
- **Section "g" (Benefit Name)**: Missing from the draft. The reference includes a benefit name, but the trajectory does not attempt to include it, suggesting it may not be required under the current attributes.  

**Excluded Possibilities**  
- **Section "a" duplication**: The second write to section "a" (step 5) was allowed but did not earn a reward, confirming that duplicates are invalid.  
- **Training details (section "d")**: Not included, likely because **cohort_training** is false, and the policy does not mandate it.  

**Conclusion**  
The trajectory establishes that sections "a", "b", "e", and "f" are required based on the employee's attributes. However, the failure to include other sections (e.g., "g") or verify fields (e.g., "training_session") leaves unresolved whether additional rules apply. The policy’s reliance on up to two attributes per section remains untested for certain combinations.
