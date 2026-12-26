

### Reusable Skill for Section Selection in Onboarding Work Orders

**Key Rules and Applicability:**

1. **Always Add "a" (Appointment):**  
   - **Evidence:** Section "a" is added in **every** trajectory, and it consistently earns a reward of 1.  
   - **Rule:** "a" is required in all cases.  

2. **Add "e" (Relocation Support) if `cross_city_move` is true:**  
   - **Evidence:** In trajectories where `cross_city_move` is true (e.g., R01, R02, R05), "e" is added. When `cross_city_move` is false (e.g., R03, R04), "e" is not added.  
   - **Rule:** If the employee is moving from another city (`cross_city_move = true`), include "e".  

3. **Add "d" (Equipment Handover) if `company_equipment` is true:**  
   - **Evidence:** "d" is added when the company issues equipment (`company_equipment = true`) in most successful cases (e.g., R01, R03, R04). Exceptions (e.g., R05) often result in task failure.  
   - **Rule:** Include "d" if the company will issue equipment (`company_equipment = true`).  

4. **Add "c" (Training Schedule) if `cohort_training` is true:**  
   - **Evidence:** "c" is added when the employee attends cohort training (`cohort_training = true`) in most cases (e.g., R01, R02, R10). Exceptions (e.g., R05, R07) with `cohort_training = false` and "c" added often result in failure.  
   - **Rule:** Include "c" if the employee attends cohort training (`cohort_training = true`).  

5. **Add "f" (Remote Access) if `normally_remote` is true:**  
   - **Evidence:** "f" is added when the employee usually works remotely (`normally_remote = true`) in most cases (e.g., R03, R04, R05). Exceptions (e.g., R01, R02, R07) with `normally_remote = false` and "f" added often lead to failure.  
   - **Rule:** Include "f" if the employee typically works remotely (`normally_remote = true`).  

6. **Add "x" (Referral Award) and "y" (Anniversary Benefit) with Caution:**  
   - **Evidence:** "x" is added in most successful cases (e.g., R02, R03, R04, R10). "y" is inconsistently added (e.g., R03, R04, R05, R10).  
   - **Rule:** "x" and "y" may be optional or depend on unstated criteria. **Do not assume** their inclusion based on the given facts.  

**Unresolved Alternatives:**  
- The inclusion of "x" and "y" is ambiguous. They are often added in successful cases but not always required. Further analysis or reference material may clarify their conditions.  

**Example Application:**  
For an employee moving from another city (`cross_city_move = true`), attending cohort training (`cohort_training = true`), and working on-site (`normally_remote = false`), the required sections would be:  
- **Mandatory:** "a", "e", "c".  
- **Conditional:** "d" if `company_equipment = true`, "f" if `normally_remote = true`.  
- **Optional:** "x" and "y" (include with caution).  

**Note:** Always verify that the draft contains **each required ID exactly once** before submitting.