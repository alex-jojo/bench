---
name: multi-select-ol08-r16
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory confirms that sections are included based on the flags:  
- **Cohort training (true)** → Section `c` (training details) is included.  
- **Support requested (true)** → Section `e` (relocation details) is included.  
- **Normally remote (true)** → Section `f` (access slot) is included.  
- **Cross-city move (false)** → Section `d` (handover method) is excluded.  

**Evidence for inclusion/exclusion:**  
- **Included sections**: `a` (position/start date), `b` (contact info), `c` (training), `e` (relocation), `f` (access slot) are all required by the flags.  
- **Excluded section**: Section `d` (handover method) is not included, consistent with `cross_city_move` being false.  

**Unresolved alternatives**:  
- The policy does not explicitly rule out the need for section `d` in non-cross-city moves. The trajectory does not test this scenario, leaving it unconfirmed.  
- Section `d`’s inclusion could depend on other factors (e.g., handover method requirements) not fully specified in the flags.  

**Rules supported**:  
- Sections are included if their fields align with the flags (e.g., `cohort_training` → `c`, `support_requested` → `e`).  
- Sections are excluded if their flags are false (e.g., `cross_city_move` → `d`).  

**Untested possibility**: Whether section `d` (handover method) is required even when `cross_city_move` is false. The trajectory does not address this.
