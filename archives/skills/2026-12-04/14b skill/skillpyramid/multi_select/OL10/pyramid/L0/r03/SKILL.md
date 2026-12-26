---
name: multi-select-ol10-r03
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Conditions (from R03):**  
- **Sections included:** `a`, `b`, `d` (position/start date, contact info, handover details).  
- **Work order flags:**  
  - `cohort_training`: true  
  - `company_equipment`: true  
  - `cross_city_move`: false  
  - `support_requested`: true  
  - `normally_remote`: false  

**Established Rules:**  
1. **Section `a` (position/start date)** is **always required**.  
   - *Evidence:* Included in all successful drafts (R03), regardless of flags.  
2. **Section `d` (handover method/date)** is **required when `company_equipment` is true**.  
   - *Evidence:* `company_equipment` was true in R03, and section `d` was included.  
3. **Section `b` (contact info)** is **required when `cohort_training` is true**.  
   - *Evidence:* `cohort_training` was true in R03, and section `b` was included.  

**Unresolved Alternatives:**  
- **`support_requested` (true in R03)** did not trigger a section (e.g., relocation details).  
  - *Possibility:* Relocation sections may require `cross_city_move` (false in R03) to be true.  
  - *Unruled Out:* If `cross_city_move` is true, `support_requested` might trigger relocation sections.  

**Excluded Possibilities:**  
- **Relocation sections** (e.g., `relocation_contact`, `deadline`) are **not required** when `cross_city_move` is false, even if `support_requested` is true.  
  - *Evidence:* No such sections were included in R03 despite `support_requested` being true.  

**Limitations:**  
- A single example cannot confirm always/never rules. For instance, `section b` might also be required under other conditions (e.g., `normally_remote`).  
- Alternative explanations (e.g., `section b` being always required) remain plausible but untested.  

**Actionable Rule:**  
Include sections `a`, `b`, and `d` when `company_equipment` and `cohort_training` are true, and exclude relocation sections when `cross_city_move` is false.
