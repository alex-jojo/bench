---
name: dependency-w01-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `form_core` processing requires the `treat_core` output as a prerequisite. The trajectory demonstrates that attempting `form_core` without `treat_core` (which was not performed) resulted in a `candidate_void` failure, confirming that `treat_core` is necessary for `form_core` to succeed.  

**Observed Conditions:**  
- `calibrate_bench` and `shape_joint` were completed, producing `output:calibrate_bench` and `output:shape_joint`.  
- `form_core` was attempted but failed due to a missing prerequisite (`treat_core` not completed).  
- The workpiece was scrapped, ending the order.  

**Tested vs. Untested Possibilities:**  
- **Tested (ruled out):** `form_core` does not depend on `activate_joint` or `assemble_unit` (these were already available in starting_stock).  
- **Untested (alternative):** `form_core` might require additional outputs beyond `treat_core` (e.g., `package_unit` or `tune_unit`), but the failure was directly attributed to `treat_core` being unprocessed.  

**Alternative Explanations:**  
- The failure could be due to a tool-specific constraint (e.g., `form_core` requires a specific sequence of prior steps not explicitly documented). However, the trajectory’s terminal cause explicitly identifies the missing prerequisite as the root issue.  

**Applicability:**  
- `treat_core` must be completed before `form_core` to avoid failure. This aligns with the rule that product orders require all outputs in their acceptance rules.
