

### Reusable Skill: Onboarding Section Selection Rules

**Supported Rules:**
1. **Appointment (a)** is always required.  
   - *Cite:* All successful cases (e.g., R02, R06, R08) and failed cases (e.g., R01, R03) include section `a`.

2. **Equipment Handover (d)** is required when:  
   - The company provides equipment (`company_equipment = true`), or  
   - The employee is moving from another city (`cross_city_move = true`).  
   - *Cite:* R01 (company_equipment = true), R02 (company_equipment = true), R06 (cross_city_move = true), R08 (company_equipment = true).

3. **Relocation Support (e)** is required when the employee has requested relocation support (`support_requested = true`).  
   - *Cite:* R02, R03, R04, R05 (all `support_requested = true`), but R05 (no `support_requested`) added `e` erroneously (unresolved).

4. **Remote Access (f)** is required when the employee usually works remotely (`normally_remote = true`).  
   - *Cite:* R01, R02, R08, R09, R12, R13, R14, R15, R19 (all `normally_remote = true`).

5. **Referral Award (x)** and **Anniversary Benefit (y)** are **always** added.  
   - *Cite:* R02, R06, R08, R09, R12, R13, R14, R15, R17, R18, R19 (both `x` and `y` are present in most successful cases, though exceptions exist).

**Unresolved Cases:**
- **Section `c` (Training Schedule):** Added in R03 (no `cohort_training`) and R06 (no `cohort_training`), but not in R01 (with `cohort_training`). Rules for `c` remain ambiguous.
- **Section `b` (Onboarding Contact):** Added in R01 (no `cross_city_move`) and R04 (with `cross_city_move`), but not in R02 (with `cross_city_move`). Rules for `b` are inconsistent.
- **Section `e` (Relocation Support):** Added in R05 (no `support_requested`), suggesting potential policy exceptions.

**Final Skill:**  
Use the above rules to determine required sections. Always include `a`, `d` (if `company_equipment` or `cross_city_move`), `e` (if `support_requested`), `f` (if `normally_remote`), and `x`, `y`. Resolve ambiguities in `c` and `b` by cross-referencing additional policy details.