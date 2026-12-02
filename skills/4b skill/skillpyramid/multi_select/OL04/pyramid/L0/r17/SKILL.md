---
name: multi-select-ol04-r17
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**  

**Supported Rules:**  
1. **Training Sections (e.g., `c`)** are required when `cohort_training` is true. The trajectory confirms this: `cohort_training: true` → section `c` (training details) is included.  
2. **Contact Information (e.g., `b`)** is always required, as evidenced by its inclusion in the final draft regardless of flags.  
3. **Handover Details (e.g., `d`)** are included when `cross_city_move` is false, as seen here (`cross_city_move: false` → `d` is included).  
4. **Access Slot (e.g., `f`)** is included when `normally_remote` is true, aligning with the work order’s `normally_remote: true`.  

**Excluded Possibilities:**  
- **Relocation Sections (e.g., `e`)** are ruled out due to `cross_city_move: false` and `support_requested: false`. The trajectory omits `e` (relocation_contact, deadline), consistent with this rule.  
- **Benefit Section (e.g., `g`)** is not included despite the reference data. This could reflect a policy that excludes benefits unless explicitly tied to relocation or other attributes, but this remains untested.  

**Unresolved Alternatives:**  
- **Section `g` (benefits)** may be required in scenarios where `relocation_deadline` or `benefit_name` are explicitly tied to employee attributes (e.g., `normally_remote`), but the current evidence does not confirm this.  
- **Section `e` (relocation)** might be required if `support_requested` were true, but the trajectory’s `support_requested: false` rules it out here.  

**Trajectory Evidence:**  
- **R17**: The final draft includes sections `a`, `b`, `c`, `d`, `f`, omitting `e` and `g`. This aligns with `cohort_training: true`, `cross_city_move: false`, and `normally_remote: true`, but contradicts the inclusion of `e`/`g` in the reference.  

**Conclusion:**  
The policy prioritizes training, contact, and remote-specific sections, while excluding relocation and benefits based on flags. Unresolved cases involve scenarios where `support_requested` or `normally_remote` could trigger additional sections.
