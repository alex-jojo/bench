

### Reusable Skill for Onboarding Letter Preparation

**Rule Summary**  
The onboarding letter must include **sections a, b, and f** unconditionally. Additional sections are conditionally required based on the employee's attributes:

- **Section e** (relocation contact and deadline) is required **if `cross_city_move` is true**.
- **Section d** (handover method and date) is required **if `company_equipment` is true**.
- **Section c** (training session and date) is required **if `cohort_training` is true**.

---

### Evidence and Analysis

#### **Universal Sections (Always Required)**  
- **Section a** (position, start date): Present in all successful cases (e.g., R03, R05, R17).  
- **Section b** (contact name, email): Always included in successful drafts (e.g., R03, R13, R19).  
- **Section f** (access slot): Consistently present in successful cases (e.g., R03, R05, R17).  

#### **Conditional Sections**  
- **Section e** (relocation info): Appears **only when `cross_city_move` is true** (R01, R02, R03, R09). When `cross_city_move` is false, section e is excluded (e.g., R05, R08).  
- **Section d** (handover method/date): Required **only when `company_equipment` is true** (R02, R04, R06). When `company_equipment` is false, section d is omitted (e.g., R03, R05).  
- **Section c** (training session/date): Appears **when `cohort_training` is true** (R03, R06, R13, R19). However, **R05** is an exception: `cohort_training` is true but section c is omitted, and the task still succeeds. This suggests either:  
  - Section c is not required in all `cohort_training` cases (e.g., if `normally_remote` is false, as in R05), or  
  - The training fields may be optional in some contexts, though this is unresolved.  

#### **Unresolved Cases**  
- **Section x** (referral code): Appears in some cases (e.g., R02, R10, R14) but is not required for task success. Its inclusion does not correlate with any flag, suggesting it is **not required**.  
- **Section c** in R05: Conflicts with the rule that `cohort_training` implies section c. Further data or clarification may be needed to resolve this ambiguity.  

---

### Final Skill  
Include **sections a, b, and f** unconditionally. Add **section e** if `cross_city_move` is true, **section d** if `company_equipment` is true, and **section c** if `cohort_training` is true. Avoid duplicates and ensure all fields are copied correctly from the work order.  

**Cited Trajectories**: R01, R03, R05, R06, R09, R13, R17, R19.  
**Unresolved Alternative**: Section c's inclusion when `cohort_training` is true may depend on additional factors (e.g., `normally_remote`).