---
name: multi-select-ol07-r15
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Section a (Position, Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (e.g., R15).  
   - *Applicability:* Irrespective of attributes (always required).  

2. **Section b (Contact Name, Email):** Always required.  
   - *Evidence:* Included in all successful attempts (e.g., R15).  
   - *Applicability:* Irrespective of attributes (always required).  

3. **Section e (Relocation Contact, Deadline):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in R15 (cross_city_move: true).  
   - *Applicability:* Triggers when `cross_city_move` is true.  

4. **Section f (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* Included in R15 (normally_remote: true).  
   - *Applicability:* Triggers when `normally_remote` is true.  

**Unresolved Alternatives:**  
- **Section f dependency:** Could it depend on `start_date` instead of `normally_remote`?  
  - *Evidence:* `start_date` is in section a, but section f is included in R15 regardless.  
  - *Status:* Unresolved; policy allows up to two attributes, but this case uses `normally_remote`.  
- **Other attributes (e.g., `support_requested`, `company_equipment`):**  
  - *Evidence:* Not included in R15 despite `support_requested` being false.  
  - *Status:* Untested; no evidence rules them out, but they may not trigger specific sections.  

**Excluded Possibilities:**  
- **Section e not required when `cross_city_move` is false:**  
  - *Evidence:* R15 includes section e when `cross_city_move` is true.  
  - *Status:* Confirmed by R15.  

**Caveats:**  
- A single example cannot establish "always" or "never" rules.  
- Other attribute combinations (e.g., `normally_remote` + `cross_city_move`) may influence section inclusion, but this case does not test them.  

**Trajectory Reference:**  
- **R15:** Confirms inclusion of sections a, b, e, f under `cross_city_move` and `normally_remote` being true.
