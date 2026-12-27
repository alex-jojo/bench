---
name: dependency-w12-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The assembly-station output (`output:assemble_unit`) requires the `output:form_core` as a prerequisite, which was not completed in the trajectory. The evidence from the failed attempt to run `assemble_unit` (step 5) confirms that missing `form_core` caused the candidate to be voided, ruling out the possibility of completing the assembly without it.  

**Observed Conditions:**  
- `output:activate_joint` and other outputs (e.g., `shape_joint`, `tune_unit`, `treat_core`) were produced, but `form_core` was not.  
- The `assemble_unit` step failed due to a missing prerequisite (`form_core`), as indicated by the terminal cause `"missing_processing_prerequisite"`.  

**Untested Possibility:**  
Whether the `assemble_unit` could theoretically succeed without `form_core` (e.g., if the activation joint alone sufficed) remains unconfirmed. The evidence only rules out the possibility of completing assembly without `form_core`, not whether alternative inputs might suffice.  

**Alternative Explanations:**  
- The failure could also stem from other unobserved dependencies (e.g., `calibrate_bench` or `shape_joint` not being fully validated).  
- The `form_core` might have been skipped due to resource constraints (e.g., work units) rather than a logical requirement.  

**Supported Rules:**  
- `assemble_unit` requires `form_core` (confirmed by the failed attempt).  
- Processing is single-use; missing prerequisites permanently scrap the workpiece.  
- The terminal cause `"missing_processing_prerequisite"` directly links the failure to unmet input requirements.
