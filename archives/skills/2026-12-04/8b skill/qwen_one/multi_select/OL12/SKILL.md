

### Reusable Skill for Onboarding Letter Preparation

**Supported Rules:**
1. **Section A (Position & Start Date):** Always required.  
   - *Applicability:* Mandatory for all employees.  
   - *Evidence:* Present in all historical episodes (R01–R20).

2. **Section B (Contact Name & Email):** Always required.  
   - *Applicability:* Mandatory for all employees.  
   - *Evidence:* Present in all historical episodes (R01–R20).

3. **Section C (Training Session & Date):** Required if `cohort_training` is true.  
   - *Applicability:* Conditional on training attendance.  
   - *Evidence:* Included in R02, R03, R09, R10, R15, R19 (where `cohort_training` is true).

4. **Section D (Handover Method & Date):** Required if `company_equipment` is true.  
   - *Applicability:* Conditional on equipment issuance.  
   - *Evidence:* Included in R01, R03, R06, R07, R13, R14, R17, R20 (where `company_equipment` is true).

5. **Section E (Relocation Contact & Deadline):** Required if `support_requested` is true.  
   - *Applicability:* Conditional on relocation support.  
   - *Evidence:* Included in R01, R03, R07, R08, R13, R14, R17 (where `support_requested` is true).

**Unresolved Cases:**
- **Section F (Access Slot):** Inconsistent inclusion.  
  - *Observations:* Included in some episodes (e.g., R02, R04, R05, R06, R08, R09, R10, R11, R15, R16, R18, R19) but absent in others (e.g., R01, R07, R13, R17, R20).  
  - *Hypothesis:* May depend on `normally_remote` being true, but exceptions exist (e.g., R01 has `normally_remote` true but no section F). Further analysis required.

**Application to Current Instance (R01):**
- `cohort_training` = false → skip section C.  
- `company_equipment` = true → include section D.  
- `support_requested` = true → include section E.  
- `normally_remote` = true → unresolved for section F.  
- **Final Sections:** A, B, D, E.  

**Skill Summary:**  
The onboarding letter must always include sections A (position/start date) and B (contact details). Sections C, D, and E are conditionally required based on `cohort_training`, `company_equipment`, and `support_requested`, respectively. Section F’s inclusion remains unresolved and may require additional criteria.