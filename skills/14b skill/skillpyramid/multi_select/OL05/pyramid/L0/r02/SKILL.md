---
name: multi-select-ol05-r02
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rules (Established by Trajectory R02):**
1. **Section "a" (Position & Start Date)** is always required.  
   - *Evidence:* Successfully added in R02 with reward=1. Task failure occurred despite correct inclusion.  
2. **Section "b" (Contact Info)** is always required.  
   - *Evidence:* Successfully added in R02 with reward=1.  
3. **Section "d" (Handover Method & Date)** is always required.  
   - *Evidence:* Successfully added in R02 with reward=1.  
4. **Section "f" (Access Slot)** is always required.  
   - *Evidence:* Successfully added in R02 with reward=1.  
5. **Section "x" (Referral Code)** is **not** required.  
   - *Evidence:* Added in R02 but reward=0, and its omission in successful episodes would imply it is optional.  

**Unresolved Alternatives:**
- **Sections for cohort training (e.g., "e" with training_session/date)** may be required when `cohort_training=true`.  
  - *Observation:* R02 omitted this, leading to task failure.  
- **Sections for company equipment (e.g., "c")** may be required when `company_equipment=true`.  
  - *Observation:* R02 omitted this, leading to task failure.  
- **Sections for relocation support (e.g., "g")** may be required when `support_requested=true`.  
  - *Observation:* R02 omitted this, leading to task failure.  

**Excluded Possibilities:**
- **Section "x" (Referral Code)** is never required.  
  - *Evidence:* R02 added it but earned 0 reward, and no other episode links it to success.  

**Limitations:**
- A single episode cannot confirm "always required" or "never required" rules.  
- Conflicting flags (e.g., `normally_remote=false` with `cross_city_move=false`) may interact with section requirements but are unresolved here.  

**Actionable Insight:**  
Include sections "a," "b," "d," and "f" unconditionally. Test for additional sections tied to `cohort_training`, `company_equipment`, and `support_requested` in future episodes.
