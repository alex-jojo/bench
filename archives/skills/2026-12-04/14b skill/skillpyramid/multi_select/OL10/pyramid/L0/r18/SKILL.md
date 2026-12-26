---
name: multi-select-ol10-r18
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**  
- **Section `a` (Position & Start Date):** Always required (observed in R18, reward=1).  
- **Section `b` (Contact Info):** Always required (observed in R18, reward=1).  
- **Section `d` (Handover Method/Date):** Always required (observed in R18, reward=1).  
- **Section `e` (Relocation Contact/Deadline):** Required if `cross_city_move` is true (observed in R18, reward=1).  
- **Section `x` (Referral Code):** Always required (observed in R18, reward=0; likely due to incorrect field mapping or duplication).  

**Excluded Possibilities:**  
- **Section `c` (Training Session/Date):** Required if `cohort_training` is true (R18 omitted this, leading to task failure).  
- **Section `f` (Company Equipment):** Required if `company_equipment` is true (R18 omitted this, leading to task failure).  
- **Section `g` (Benefits):** Required if `benefit_name` is present in the reference (R18 omitted this, leading to task failure).  

**Unresolved Alternatives:**  
- The reward for section `x` was 0 in R18, but its inclusion was not explicitly ruled out by the policy. It may be conditionally required or incorrectly formatted.  
- The policy does not clarify whether `referral_code` (section `x`) is always required or tied to a specific flag.  

**Evidence:**  
- Task failure in R18 occurred despite correct inclusion of sections `a`, `b`, `d`, and `e`. Missing sections `c`, `f`, and `g` (training, equipment, benefits) likely caused the failure.  
- Section `x` was included but untested for correctness (reward=0), leaving its necessity unresolved.  

**Applicability:**  
- Always include sections tied to flags (`cross_city_move`, `cohort_training`, `company_equipment`) and reference fields (`benefit_name`).  
- Verify all catalog sections against the work order’s reference data, even if fields appear unused.
