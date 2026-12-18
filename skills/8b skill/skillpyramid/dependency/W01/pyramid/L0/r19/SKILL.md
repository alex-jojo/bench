---
name: dependency-w01-r19
description: |
  Provisional Skill: **Core and Joint Processing Sequence for Product Nova**
---

### Provisional Skill: **Core and Joint Processing Sequence for Product Nova**

**Supported Rules:**  
1. **Core Preparation**: `treat_core` → `form_core` must precede `assemble_unit` to ensure a valid core.  
   - Observed: `treat_core` and `form_core` were completed before `assemble_unit`, aligning with this rule.  
2. **Joint Activation**: `activate_joint` (pre-existing in starting stock) is a prerequisite for `shape_joint`.  
   - Observed: `shape_joint` was executed without explicit confirmation of `activate_joint` being used, but it was already present.  
3. **Calibration Dependency**: `calibrate_bench` must occur before `assemble_unit` to ensure alignment.  
   - Observed: `calibrate_bench` was completed before `assemble_unit`, satisfying this rule.  

**Applicability:**  
- These steps are necessary for the product-nova acceptance rule, which requires outputs from `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, and `assemble_unit`.  
- The rejection at submission (terminal cause: "publication_rejected") rules out that these steps alone suffice, indicating missing dependencies (e.g., `tune_unit`, `package_unit`, or additional calibration).  

**Unresolved Cases:**  
- **Untested Possibility**: The product-nova might require `tune_unit` or `package_unit` to complete the acceptance rule.  
- **Ruled Out**: The sequence `treat_core` → `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` is insufficient without further processing.  

**Alternative Explanations:**  
- The rejection could stem from missing `tune_unit` (tuning the assembled unit) or `package_unit` (final packaging).  
- A misordered dependency (e.g., `calibrate_bench` after `assemble_unit`) might have invalidated the product, though the observed steps followed the correct sequence.  

**Key Constraint:**  
A single trajectory cannot confirm or deny the necessity of `tune_unit` or `package_unit`, as the rejection could arise from any unmet requirement in the product-nova acceptance rule.
