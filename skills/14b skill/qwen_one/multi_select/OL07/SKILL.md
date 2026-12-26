

### Skill: Section Selection for Onboarding Work Orders

**Key Rules:**
1. **Always add section "a" (Appointment)**.  
   - Observed in all successful cases (e.g., R02, R06, R08, R12, R17, R18, R19).

2. **Add "d" (Equipment handover)** if **company_equipment is true**.  
   - Consistent in R01 (true → added), R02 (true → added), R06 (false → not added), R12 (false → added, but task failed).  
   - *Unresolved*: In R12, "d" was added despite company_equipment being false, suggesting ambiguity in this rule.

3. **Add "e" (Relocation support)** if **support_requested is true**.  
   - Valid in R02 (true → added), R06 (true → added), R14 (false → not added).  
   - *Counterexample*: R01 (false → added, task failed), R08 (false → added, task succeeded).  
   - *Unresolved*: "e" may not strictly depend on support_requested.

4. **Add "f" (Remote access)** if **normally_remote is true**.  
   - Observed in R01 (true → added), R02 (true → added), R08 (true → added), R12 (false → added, task failed).  
   - *Unresolved*: "f" may be added regardless of normally_remote.

5. **Add "x" (Referral award) and "y" (Anniversary benefit)** in all cases.  
   - Present in most successful cases (e.g., R02, R06, R08, R12, R14, R17, R18, R19).

6. **Add "b" (Onboarding contact)** if **cross_city_move is true**.  
   - Valid in R06 (true → added), R14 (true → added), R17 (true → added).  
   - *Counterexample*: R03 (true → added, task failed), R05 (true → added, task failed).

7. **Add "c" (Training schedule)** if **cohort_training is false**.  
   - Observed in R03 (false → added), R05 (true → added, task failed), R06 (false → added).  
   - *Unresolved*: "c" may be added when cohort_training is false, but exceptions exist.

**Unresolved Cases:**
- **"d"** and **"f"** may not strictly depend on company_equipment or normally_remote, respectively.  
- **"e"** is inconsistently added when support_requested is false.  
- **"c"** is sometimes added when cohort_training is true (e.g., R05), contradicting the rule.  

**Conclusion:**  
The core rule is to always include **"a"**, **"x"**, and **"y"**. Conditionally add **"d"**, **"e"**, **"f"**, **"b"**, and **"c"** based on the facts, but verify for exceptions. Prioritize "d" for company_equipment, "e" for support_requested, and "b" for cross_city_move. Resolve ambiguities by checking for overlapping conditions or revisiting policy documentation.