---
name: multi-select-ol10-r06
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (from R06):**  
- **Sections `a` (position/start date)** and **`b` (contact details)** are always included, as they are foundational to onboarding.  
- **Section `d` (handover method/date)** and **`f` (access slot)** are included when their fields are explicitly provided in the work order, regardless of flag states (e.g., `cross_city_move` was false, `normally_remote` was true).  

**Excluded Possibilities:**  
- **Company equipment (`company_equipment`: true) is not addressed in the draft**, suggesting no catalog section maps to this flag in this instance.  
- **Relocation support (`support_requested`: false, `cross_city_move`: false)** does not trigger any section inclusion here, but this is untested (no evidence rules it out).  

**Unresolved Alternatives:**  
- The inclusion of **section `d`** (handover details) may depend on `handover_method` being non-null, not on `cross_city_move` or `normally_remote`.  
- **Section `f`** (access slot) may be required only when `normally_remote` is true, but this is not confirmed (only one example).  

**Limitations:**  
A single episode cannot establish universal rules. For example, `company_equipment` may require a section in other cases, or `cross_city_move` might trigger sections not tested here. Alternative explanations (e.g., policy changes, missing data) remain plausible.
