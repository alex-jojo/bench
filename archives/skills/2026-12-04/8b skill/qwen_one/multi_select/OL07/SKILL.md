

### Reusable Skill for Onboarding Letter Preparation

**Supported Rules:**
1. **Section A (Position & Start Date):** Always included.  
   - *Applicability:* Mandatory for all employees.  
   - *Evidence:* All historical records (R01-R20) include Section A.

2. **Section B (Contact Name & Email):** Always included.  
   - *Applicability:* Mandatory for all employees.  
   - *Evidence:* All historical records (R01-R20) include Section B.

3. **Section C (Training Session & Date):** Included if `cohort_training` is true.  
   - *Applicability:* Conditional on training attendance.  
   - *Evidence:* R01, R03, R05, R06, R10, R11, R13, R14, R17 include Section C when `cohort_training` is true; excluded otherwise (e.g., R03, R04, R07).

4. **Section D (Handover Method & Date):** Included if `company_equipment` is true.  
   - *Applicability:* Conditional on equipment issuance.  
   - *Evidence:* R01, R03, R05, R06, R10, R11, R13, R14, R17 include Section D when `company_equipment` is true; excluded otherwise (e.g., R04, R05, R07).

5. **Section E (Relocation Contact & Deadline):** Included if `cross_city_move` is true **or** `support_requested` is true.  
   - *Applicability:* Conditional on relocation needs.  
   - *Evidence:* R03, R04, R05, R06, R07, R09, R10, R11, R13, R14, R17 include Section E when either flag is true; excluded otherwise (e.g., R01, R02, R08).

6. **Section F (Access Slot):** Included if `normally_remote` is true.  
   - *Applicability:* Conditional on remote work status.  
   - *Evidence:* R01, R03, R04, R05, R06, R08, R10, R11, R13, R14, R17 include Section F when `normally_remote` is true; excluded otherwise (e.g., R02, R05, R07, R15).

**Unresolved Cases:**
- **Section Y (Benefit Name):** Inconsistent inclusion.  
  - *Evidence:* Only included in R09 and R18 (e.g., when `benefit_name` is present and `cross_city_move` is true).  
  - *Unresolved:* Requires further analysis to determine if it depends on `normally_remote`, `cross_city_move`, or other flags.

**Implementation Guidance:**
- Always include Sections A and B.  
- Use conditional logic to include Sections C, D, E, and F based on the flags.  
- Avoid duplicates (e.g., R07’s duplicate Section A).  
- Verify field values match the reference data.  
- Exclude Section Y unless additional rules clarify its dependency.  

This skill ensures compliance with the company’s policy while avoiding errors from incomplete or redundant sections.