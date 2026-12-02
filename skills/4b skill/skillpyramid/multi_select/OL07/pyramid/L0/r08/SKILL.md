---
name: multi-select-ol07-r08
description: |
  Provisional Skill: Onboarding Letter Section Inclusion and Field Accuracy
---

### Provisional Skill: Onboarding Letter Section Inclusion and Field Accuracy  
**Supported Rules**:  
- **Sections a, b, d are always required**: The draft includes sections `a` (position/start date), `b` (contact info), and `d` (handover details), which match the reference data and are required by policy. These sections are correctly filled with the work order’s fields.  
- **Section f is conditionally required**: The reference data includes section `f` (access slot), but the work order’s `access_slot` field is explicitly defined as `"2027-07-26 14:00 UTC"`. However, the draft incorrectly uses `"2028-07-17 14:00 UTC"`, which violates the field accuracy rule.  

**Evidence for Exclusion**:  
- **Section f’s incorrect date** is the sole error in the draft. The policy does not explicitly rule out section `f` based on flags (e.g., `normally_remote` is true, but the access slot is not tied to this attribute). The error is a **wrong field value**, not a missing section.  

**Untested Possibility**:  
- **The access slot date could be misread from the work order** (e.g., a typo in "2028-07-17" instead of "2027-07-26"). This is an **unresolved alternative explanation** for the error, as the policy does not address human input errors in field values.  

**Preserved Alternatives**:  
- **Sections a, b, d** are confirmed correct and required.  
- **Section f** is conditionally required but failed due to a field value error, not a missing section.  

**Trajectory ID**: R08, Step 4 (section `f` with incorrect date).
