

### Reusable Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always included.  
   - *Applicability:* Required for all employees.  
   - *Evidence:* Present in all successful drafts (R03, R05, R06, R13, R18, R19, etc.).

2. **Section 'b' (Contact Info):** Always included.  
   - *Applicability:* Required for all employees.  
   - *Evidence:* Consistently present in all drafts (R01, R02, R03, etc.).

3. **Section 'c' (Training):** Included if `cohort_training` is true.  
   - *Applicability:* Conditional on training attendance.  
   - *Evidence:* Included in R03 (cohort_training: true), R06 (cohort_training: true), but excluded in R01 (cohort_training: false).

4. **Section 'd' (Handover Method & Date):** Included if `handover_method` is "courier delivery".  
   - *Applicability:* Conditional on handover logistics.  
   - *Evidence:* Included in R06 (courier delivery), R07 (courier delivery), but excluded in R01 (desk pickup).

5. **Section 'e' (Relocation):** Included if `cross_city_move` is true.  
   - *Applicability:* Conditional on relocation.  
   - *Evidence:* Included in R01 (cross_city_move: true), R03 (cross_city_move: true), but excluded in R06 (cross_city_move: false).

6. **Section 'f' (Access Slot):** Always included.  
   - *Applicability:* Required for all employees.  
   - *Evidence:* Present in most drafts (R03, R05, R06, R13, R18, R19), but missing in R01 (possibly due to incorrect data or unobserved rule).

**Unresolved Alternatives:**
- **Section 'x' (Referral Code):** Inconsistent inclusion.  
  - *Evidence:* Included in R02 (company_equipment: true), R07 (company_equipment: true), but excluded in R03 (company_equipment: false) and R05 (company_equipment: true).  
  - *Possibility:* May depend on `support_requested` or `company_equipment`, but no clear rule emerges from the data.

**Counterexamples:**
- **R01:** `normally_remote` is true, but section 'f' is missing.  
- **R04:** Incorrect `access_slot` date (2028-07-17) included, but section 'f' is present.  
- **R02:** Section 'x' included despite `support_requested` being true (but no direct link).

**Conclusion:**  
The skill prioritizes sections a, b, c, d, e, and f based on flags, while section 'x' remains unresolved. Always verify field values for accuracy, especially for 'f' and 'x'.