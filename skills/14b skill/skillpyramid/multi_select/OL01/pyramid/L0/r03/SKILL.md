---
name: multi-select-ol01-r03
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observations from Trajectory R03:**
- Sections **a**, **b**, **c**, and **d** were written, but the task failed (`task_success: false`). The draft included a **duplicate section "a"** (reward 0 for the second attempt) and no explicit sections addressing **company_equipment** (true), **support_requested** (true), or **relocation** details (despite `relocation_contact` and `relocation_deadline` in the reference data).
- The submitted draft lacked sections for **relocation support** (even though `support_requested: true`) and **company equipment issuance** (despite `company_equipment: true`).

**Established Rules:**
1. **`cohort_training: true`** → Requires section **c** (training details) ✅ (observed in trajectory).
2. **`normally_remote: false`** → Likely triggers inclusion of **access_slot** or on-site setup sections (not explicitly tested here).
3. **`support_requested: true`** → Should include a **relocation support** section (missing in trajectory R03, suggesting a gap).

**Untested Possibilities:**
- Whether **company_equipment: true** requires a dedicated equipment issuance section (not written in R03).
- Whether **cross_city_move: false** excludes relocation-related sections (though `relocation_deadline` exists in the reference data, implying some inclusion).

**Unresolved Alternatives:**
- The policy may require **all** reference data fields to be used, but the trajectory’s failure suggests otherwise.
- Duplicate sections (e.g., section "a") do not improve the draft and may trigger penalties.

**Conclusion:**  
Sections are conditionally required based on flags (e.g., `cohort_training` → section **c**). However, **`support_requested`** and **`company_equipment`** may require additional sections not explicitly tested here. Avoid duplicates; ensure all flagged conditions are mapped to sections. Further evidence is needed to confirm rules for untested attributes.
