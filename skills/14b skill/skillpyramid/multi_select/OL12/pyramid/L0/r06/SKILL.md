---
name: multi-select-ol12-r06
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Include "Remote access" (f)** when `normally_remote` is **true** (employee usually works remotely).  
- **Include "Equipment handover" (d)** when `company_equipment` is **true** (company issues equipment).  
- **Exclude "Relocation support" (e)** when `support_requested` is **false** (no relocation support requested).  

**Observations from Trajectory (R06):**  
- `normally_remote = true` → Remote access (f) should be included, but it was **untested** in the example (not added).  
- `company_equipment = true` → Equipment handover (d) was correctly included (rewarded).  
- `support_requested = false` → Relocation support (e) was **incorrectly added** (rewarded, but this contradicts the policy).  

**Unresolved Alternatives:**  
- **Appointment (a)** and **Onboarding contact (b)** were added in the example, but their inclusion is **untested** (no reward or exclusion).  
- **Referral award (x)** and **Anniversary benefit (y)** were added but are **unrelated** to the given facts.  

**Key Takeaway:**  
The evidence confirms rules for `f` and `d` based on facts. The example's inclusion of `e` and omission of `f` likely caused the task failure. Alternative sections (a, b, x, y) require further testing to determine applicability.
