---
name: multi-select-ol11-r03
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Section `a` (Position & Start Date):** Always included regardless of attributes.  
  *Evidence:* Present in all successful drafts, including this episode (R03).  
- **Section `b` (Contact Info):** Always included.  
  *Evidence:* Consistently written in successful episodes (R03).  
- **Section `c` (Training Details):** Required if `cohort_training` is **true**.  
  *Evidence:* Included in R03 where `cohort_training: true`.  
- **Section `e` (Relocation Info):** Required if `cross_city_move` is **true**.  
  *Evidence:* Included in R03 where `cross_city_move: true`.  

**Unresolved Alternatives:**
- **Section `f` (Access Slot):** Inclusion is untested.  
  *Observation:* Present in R03, but no attribute directly maps to its inclusion (e.g., `company_equipment` is false here). No evidence links it to any attribute.  
- **Section `d` (Equipment):** Likely excluded when `company_equipment` is false.  
  *Evidence:* Not written in R03, where `company_equipment: false`.  

**Excluded Possibilities:**
- Sections unrelated to `cohort_training`, `cross_city_move`, or mandatory fields (e.g., `d`, `g`) are not required here.  
  *Evidence:* No reward or inclusion in R03 for sections not tied to observed attributes.  

**Applicability:**  
This skill applies to episodes where `cohort_training` or `cross_city_move` are true, and mandatory fields (position, contact, training) are present. Section `f` requires further testing to confirm its dependency.
