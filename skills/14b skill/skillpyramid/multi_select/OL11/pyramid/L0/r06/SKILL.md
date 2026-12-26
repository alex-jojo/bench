---
name: multi-select-ol11-r06
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Include "Training schedule" (c)** when `cohort_training` is **true**.  
- **Include "Equipment handover" (d)** when `company_equipment` is **true**.  
- **Include "Remote access" (f)** when `normally_remote` is **true**.  
- **Exclude "Relocation support" (e)** when `support_requested` is **false** (as in this case).  

**Evidence from Trajectory (R06):**  
- `cohort_training = true` → Section **c** (Training schedule) was **not added** (rewarded steps included **a**, **b**, **e**, **x**).  
- `company_equipment = true` → Section **d** (Equipment handover) was **not added**.  
- `normally_remote = true` → Section **f** (Remote access) was **not added**.  
- `support_requested = false` → Section **e** (Relocation support) was **added** (rewarded), but this may be **incorrect** (evidence rules it out).  

**Untested Possibilities:**  
- Whether sections **c**, **d**, and **f** are **required** under the given facts (trajectory failed, so their absence may have caused the error).  
- Whether **x** (Referral award) is ever required (no facts justify its inclusion here).  

**Unresolved Cases:**  
- The policy may require **a** and **b** unconditionally (they were added and rewarded), but their necessity is unclear.  
- The failure to include **c**, **d**, and **f** may have caused the task to fail, but this is not confirmed by the outcome alone.  

**Citations:**  
- Trajectory R06: `cohort_training = true`, `company_equipment = true`, `normally_remote = true`, `support_requested = false`.  
- Sections **c**, **d**, **f** were **untested** in this case.  
- Section **e** was **incorrectly added** (evidence rules it out).
