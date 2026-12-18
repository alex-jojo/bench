---
name: dependency-w04-r19
description: |
  Provisional Skill: Core and Joint Processing Sequence for Product-Luma
---

### Provisional Skill: Core and Joint Processing Sequence for Product-Luma  
**Supported Rules:**  
1. **Core Preparation:** `treat_core` → `form_core` (treatment precedes forming).  
2. **Joint Activation:** `shape_joint` → `activate_joint` (shaping precedes activation).  
3. **Tuning:** `tune_unit` must be performed after core and joint steps.  
4. **Assembly and Packaging:** `assemble_unit` and `package_unit` are required for product-luma acceptance.  

**Applicability:**  
- Observed in trajectory R19: `treat_core`, `form_core`, `shape_joint`, `activate_joint`, `tune_unit` were completed, but `assemble_unit` and `package_unit` were missing.  
- Submission via `finish_work_order` failed due to incomplete outputs (terminal cause: "publication_rejected").  

**Unresolved Cases:**  
- **Untested Possibility:** Could `assemble_unit` or `package_unit` be optional in some configurations?  
- **Evidence Rules Out:** The rejection in R19 confirms that both `assemble_unit` and `package_unit` are required for product-luma acceptance. A single trajectory cannot establish an "always" rule, but this case rules out omitting these steps.  

**Preserved Alternatives:**  
- If `assemble_unit` or `package_unit` are not performed, the product-luma may still meet local criteria (e.g., via `deliver`), but the terminal outcome here explicitly rejects publication.  
- Independent operations (e.g., `calibrate_bench`) are already satisfied via starting stock.  

**Key Observation:**  
The sequence `treat_core` → `form_core` → `shape_joint` → `activate_joint` → `tune_unit` is necessary but insufficient. Final steps `assemble_unit` and `package_unit` are critical for product-luma acceptance.
