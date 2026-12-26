

### Reusable Skill for Onboarding Section Selection

#### **Core Rules**
1. **Always include "a" (Appointment)**  
   - *Evidence*: Every successful and unsuccessful trajectory starts with adding "a" and receives a reward. This is a mandatory section.

2. **Include "e" (Relocation support) when `support_requested` is true**  
   - *Evidence*: In successful cases (e.g., R02, R06, R10, R17), "e" was added when `support_requested` was true. Exceptions like R03 (task failed) and R14 (task failed) suggest this rule holds when combined with other conditions (e.g., `company_equipment` or `normally_remote`).

3. **Include "d" (Equipment handover) when `company_equipment` is true**  
   - *Evidence*: R01, R03, R12, R17, and R19 added "d" when `company_equipment` was true. However, R02 (task succeeded) added "d" despite `company_equipment` being false, indicating this rule may have exceptions or require further refinement.

4. **Include "x" (Referral award) when `normally_remote` is true**  
   - *Evidence*: R02, R06, R17, and R19 added "x" when `normally_remote` was true. R10 (task succeeded) added "x" despite `normally_remote` being false, suggesting this rule may not be absolute.

5. **Include "y" (Anniversary benefit) when `normally_remote` is true**  
   - *Evidence*: R06, R10, R12, and R17 added "y" when `normally_remote` was true. R10 (task succeeded) added "y" despite `normally_remote` being false, indicating potential exceptions.

6. **Include "b" (Onboarding contact) when `cross_city_move` is true and `support_requested` is false**  
   - *Evidence*: R01 (task failed) and R07 (task failed) added "b" under these conditions. R02 (task succeeded) skipped "b" despite `cross_city_move` being true, suggesting this rule may not be universally applicable.

7. **Include "c" (Training schedule) when `cohort_training` is true**  
   - *Evidence*: R04 (task succeeded) and R19 (task succeeded) added "c" when `cohort_training` was true. R05 (task failed) added "c" despite `cohort_training` being true, indicating possible missing dependencies.

#### **Unresolved Cases**
- **Section "d" (Equipment handover)**: Its inclusion does not consistently align with `company_equipment` (e.g., R02 added "d" when `company_equipment` was false). Further analysis is needed to determine if other facts (e.g., `normally_remote`) influence this rule.
- **Sections "x" and "y"**: Their inclusion appears tied to `normally_remote`, but exceptions exist (e.g., R10 added "x" and "y" when `normally_remote` was false). Additional conditions or counterexamples may refine these rules.

#### **Summary**
- **Mandatory**: Always add "a".
- **Conditional**: Add "e" if `support_requested` is true; add "d" if `company_equipment` is true; consider "x" and "y" based on `normally_remote`, but verify with exceptions.
- **Unresolved**: Dependencies for "d", "x", and "y" require further validation against counterexamples.