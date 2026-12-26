

### Reusable Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always included.  
   - *Applicability:* Mandatory for all cases.  
   - *Evidence:* All successful attempts (R01, R03, R07, R08, R11, R16, R17, R18, R20) include section 'a'.

2. **Section 'b' (Contact Info):** Always included.  
   - *Applicability:* Mandatory for all cases.  
   - *Evidence:* All successful attempts include section 'b'.

3. **Section 'e' (Relocation Contact & Deadline):** Included if **cross_city_move** is true **or** **support_requested** is true.  
   - *Applicability:* Conditional on flags.  
   - *Evidence:*  
     - Included in R01 (cross_city_move: true), R03 (support_requested: true), R07 (support_requested: true), R08 (cross_city_move: true), R11 (cross_city_move: true), R16 (support_requested: true), R18 (cross_city_move: true), R20 (support_requested: true).  
     - Excluded in R06 (cross_city_move: false, support_requested: false), R17 (cross_city_move: false, support_requested: false).  

4. **Section 'c' (Training Session & Date):** Included if **cohort_training** is true.  
   - *Applicability:* Conditional on flag.  
   - *Evidence:* Included in R04, R05, R10, R11, R12, R13, R14, R15, R16, R17, R20 (cohort_training: true). Excluded in R01, R03, R06, R07, R08, R09, R18 (cohort_training: false).  

5. **Section 'd' (Handover Method & Date):** Included if **normally_remote** is true.  
   - *Applicability:* Conditional on flag.  
   - *Evidence:* Included in R06, R07, R08, R15, R17, R18 (normally_remote: true). Excluded in R01, R03, R04, R05, R09, R10, R11, R12, R13, R14, R16, R20 (normally_remote: false).  

6. **Section 'f' (Access Slot):** Included if **normally_remote** is true **or** **cross_city_move** is true.  
   - *Applicability:* Conditional on flags.  
   - *Evidence:*  
     - Included in R04 (cross_city_move: false, normally_remote: false) → *Unresolved* (conflict).  
     - Included in R07, R08, R15, R17, R18 (normally_remote: true).  
     - Excluded in R01 (cross_city_move: true, normally_remote: false) → *Unresolved* (conflict).  

**Unresolved Alternatives:**  
- **Section 'f' inclusion:** Conflicting cases where flags (normally_remote, cross_city_move) do not align with inclusion/exclusion (e.g., R01, R04).  
- **Section 'e' inclusion:** R06 and R17 (cross_city_move: false, support_requested: false) exclude section 'e', but other cases with similar flags include it (e.g., R07).  

**Policy Compliance:**  
- All rules align with the fixed policy of including sections based on flags.  
- Unresolved cases require further validation or additional criteria (e.g., company_equipment or referral_code).  

**Skill Summary:**  
The onboarding letter must always include sections 'a' and 'b'. Sections 'c', 'd', and 'e' depend on specific flags (cohort_training, normally_remote, cross_city_move/support_requested). Section 'f' is conditionally included based on normally_remote or cross_city_move, but exceptions exist. Resolving conflicts requires deeper flag analysis or additional context.