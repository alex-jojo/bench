---
name: multi-select-ol10-r02
description: |
  Provisional Skill: Conditional Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Conditional Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Company Equipment Section (c):** Required when `company_equipment` is **true** (observed in this case, but missing from the draft).  
- **Relocation Support Section (e):** Required when `support_requested` is **true** (observed here, but missing from the draft).  
- **Referral Code Section (x):** Not required even if `normally_remote` is **true** (evidenced by the 0 reward for section x, despite correct field values).  

**Applicability:**  
- Sections must be included based on specific flags (e.g., `company_equipment`, `support_requested`).  
- `normally_remote` does **not** guarantee inclusion of section x.  

**Unresolved Alternatives:**  
- Whether `normally_remote` affects other sections (e.g., access slot or training details) remains untested.  
- The exact catalog section IDs for equipment (`c`) and relocation (`e`) are inferred from policy, but their explicit definitions are not confirmed here.  

**Evidence:**  
- Trajectory R02: Task failed due to missing required sections (c, e) despite correct inclusion of sections a, b, d, f.  
- Section x was included but earned 0 reward, indicating it was unneeded under current conditions.  

**Conclusion:**  
Always include sections tied to `company_equipment` and `support_requested` when true. Avoid assuming section x is required based on `normally_remote` alone.
