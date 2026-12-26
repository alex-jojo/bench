---
name: multi-select-ol04-r12
description: |
  Provisional Skill: Section Inclusion Based on Reference Data Accuracy
---

### Provisional Skill: Section Inclusion Based on Reference Data Accuracy

**Supported Rules:**
- **Section `f` (Access Slot)** is required when the `access_slot` field is present in the work order's reference data. The fields must be copied directly from the reference to ensure accuracy (e.g., `access_slot` was incorrectly set to "2028-07-17" in the draft, but the reference specifies "2027-07-26").  
- **Sections `a`, `b`, and `d`** are required when the work order includes `position/start_date`, `contact_name/contact_email`, and `handover_method/handover_date`, respectively. These sections were correctly included in the draft.  

**Applicability:**  
- The inclusion of sections depends on the presence of specific fields in the work order's reference data. Fields must be copied verbatim to avoid errors (e.g., the incorrect date in section `f` caused the task to fail).  
- The flags (`company_equipment`, `cross_city_move`, etc.) do not directly dictate section inclusion in this case, as the draft omitted sections that might relate to these flags (e.g., no section for equipment issuance despite `company_equipment: true`).  

**Unresolved Alternatives:**  
- **Untested Possibility:** Sections may be conditionally required based on flags (e.g., `company_equipment: true` might require a section about equipment distribution).  
- **Evidence-Ruled-Out Possibility:** The presence of `normally_remote: true` does not appear to trigger additional sections in this instance, but this cannot be generalized without further data.  

**Citations:**  
- Trajectory `R12` shows that section `f` failed due to a mismatch between the draft (`2028-07-17`) and reference (`2027-07-26`).  
- Sections `a`, `b`, and `d` were rewarded (`reward: 1`) when fields matched the reference.
