

### Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules**  
1. **Section a (Position & Start Date)**: Always included.  
   - *Applicability*: Required for all employees.  
   - *Evidence*: Present in all successful and failed episodes (R01-R20).  

2. **Section b (Contact Name & Email)**: Always included.  
   - *Applicability*: Required for all employees.  
   - *Evidence*: Present in all episodes where contact details are provided (R01-R20).  

3. **Section c (Training Session & Date)**: Included if `cohort_training` is true.  
   - *Applicability*: Required when the employee attends cohort training.  
   - *Evidence*: Included in R02, R04, R06, R07, R11, R15, R16, R18 (cohort_training = true).  

4. **Section d (Handover Method & Date)**: Included if `company_equipment` is true.  
   - *Applicability*: Required when the company issues equipment.  
   - *Evidence*: Included in R03, R04, R06, R10, R14, R19 (company_equipment = true).  

5. **Section e (Relocation Contact & Deadline)**: Included if `cross_city_move` is true.  
   - *Applicability*: Required for cross-city moves.  
   - *Evidence*: Included in R01, R04, R05, R07, R13, R16, R17 (cross_city_move = true).  

6. **Section f (Access Slot)**: Included if `normally_remote` is true.  
   - *Applicability*: Required for remote roles.  
   - *Evidence*: Included in R01, R04, R07, R10, R14, R15, R17, R19 (normally_remote = true).  

**Unresolved Cases**  
- **Section x (Referral Code)**: Not required. Including it in drafts (e.g., R02, R06) led to task failure, indicating it is optional or irrelevant.  
- **Section e with `support_requested`**: No explicit rule links `support_requested` to section e. Only `cross_city_move` triggers it.  

**Key Observations**  
- **Duplicates**: Writing duplicate sections (e.g., R03) caused task failure, emphasizing uniqueness.  
- **Counterexamples**: R05 (normally_remote = true, section f missing) and R08 (cross_city_move = false, section e missing) validate the rules.  

**Final Skill**  
Use the above rules to determine required sections based on flags. Always include sections a and b. Add sections c, d, e, or f based on their respective flags. Avoid section x unless explicitly required by policy.