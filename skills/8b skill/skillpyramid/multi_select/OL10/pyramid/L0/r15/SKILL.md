---
name: multi-select-ol10-r15
description: |
  Provisional Skill: Section Inclusion Based on Attributes and Duplicate Avoidance
---

### Provisional Skill: Section Inclusion Based on Attributes and Duplicate Avoidance

**Supported Rules:**  
1. **Section "a" (Position/Start Date)** is required when `normally_remote` is **true** (as observed in the final draft, where it was included once).  
2. **Section "c" (Training Session/Date)** is required when `cohort_training` is **true** (aligned with the successful write for section "c").  
3. **Section "f" (Access Slot)** is required when `normally_remote` is **true** (as it was included once).  

**Applicability:**  
- Sections are required based on **at most two attributes** (e.g., `normally_remote` and `support_requested` for section "a" and "f").  
- Duplicates (e.g., section "a" written twice) **invalidate the draft**, even if fields are correct.  

**Unresolved Alternatives:**  
- **Untested Possibility:** Could `support_requested` independently trigger additional sections (e.g., relocation details)? The reference includes "relocation_contact" and "relocation_deadline," but these were not written in the draft.  
- **Evidence Rules Out:** Section "d" (relocation support) is **not required** in this case, as `cross_city_move` is false and `support_requested` is true but no relocation section was included.  

**Citation:**  
- Trajectory ID `R15` shows duplicate section "a" (reward 0) and missing sections like "d," indicating conditional requirements based on attributes.  
- The final draft’s failure confirms that **duplicates disqualify the letter**, even with correct fields.  

**Note:** A single example (R15) cannot establish an "always" or "never" rule. Alternative explanations (e.g., `support_requested` triggering relocation sections) remain possible but untested.
