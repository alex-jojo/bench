---
name: multi-select-ol12-r08
description: |
  Provisional Skill: Section Inclusion and Field Accuracy Based on Flags
---

### Provisional Skill: Section Inclusion and Field Accuracy Based on Flags

**Supported Rules:**
1. **Section `e` (Relocation Details)** is required when `support_requested` is **true**, regardless of `cross_city_move` status.  
   - *Evidence:* In this case, `support_requested: true` triggered inclusion of section `e` with correct fields (`relocation_contact`, `relocation_deadline`).  
   - *Unresolved Alternative:* Could `cross_city_move` override this? Not ruled out here, as `cross_city_move: false` did not exclude the section.

2. **Section `f` (Access Slot)** must use the exact `access_slot` value from the work order.  
   - *Evidence:* The draft used an incorrect date (`2028-07-17`) instead of `2027-06-14`, causing the letter to fail despite other correct sections.  
   - *Unresolved Alternative:* Is `f` conditionally required (e.g., only if `normally_remote: false`)? Not confirmed here, as `normally_remote: true` did not prevent its inclusion.

3. **Sections `a` and `b` (Position/Start Date and Contact Info)** are always required.  
   - *Evidence:* Both were included and rewarded in this episode. No flags contradicted their inclusion.

**Excluded Possibilities:**
- The failure of the letter was **not** due to missing sections but to a **field error** in section `f`.  
- `company_equipment: false` and `cohort_training: false` did not trigger exclusion of any sections in this case.  

**Unresolved Cases:**
- The policy for sections not used here (e.g., `c`, `d`, `g`) remains undefined.  
- Whether `normally_remote: true` affects section `f` inclusion/accuracy is untested.  

**Caveat:** A single episode cannot establish universal rules. For example, `support_requested: true` might not always require section `e` if `cross_city_move: true` is also present. Always verify against the full policy.  

**Trajectory ID:** R08  
**Key Observations:**  
- Correct sections (`a`, `b`, `e`) earned rewards but did not ensure success due to an error in `f`.  
- Field accuracy (e.g., `access_slot`) is critical for task success.
