---
name: multi-select-ol11-r04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter must include **section f (access_slot)** when the employee is moving cross-city (`cross_city_move: true`). The field `access_slot` must be set to the exact date provided in the reference (`2027-12-06 09:30 UTC`).  

**Evidence for Inclusion:**  
- The work order specifies `cross_city_move: true`, and the reference includes `access_slot` as a required field.  
- Section `f` was appended in the draft, but its field value was incorrect (`2028-07-17` vs. `2027-12-06`).  

**Evidence for Exclusion:**  
- The `access_slot` field is **not required** in all cases. The error here was a **wrong value**, not the absence of the section.  
- The policy allows sections to be included based on attributes, but the correct value is critical for a successful draft.  

**Unresolved Alternatives:**  
- **Section f** might be required only if `cross_city_move` is true and `support_requested` is false (as in this case). However, the trajectory does not test this combination explicitly.  
- The `access_slot` field could be required for other attributes (e.g., `normally_remote: false`), but this remains untested.  

**Key Takeaway:**  
Section `f` is **required** for cross-city moves, but **field values must match the reference**. The error in this case was a **wrong value**, not an untested omission.
