---
name: dependency-w11-r18
description: |
  Provisional Skill: Core Formation Redundancy and Submission Requirements
---

### Provisional Skill: Core Formation Redundancy and Submission Requirements

**Supported Rules:**  
1. **Redundant Core Formation:** If the treated core (`output:treat_core`) is already present in starting_stock, the `form_core` step is unnecessary.  
   - *Applicability:* Valid when `output:treat_core` is explicitly listed in `starting_stock`.  
   - *Evidence:* The trajectory included `form_core` despite the treated core being pre-existing, but this step consumed a work unit and did not contribute to the final product acceptance.  

2. **Submission Dependency on Assembly and Calibration:**  
   - The `assemble_unit` and `calibrate_bench` steps are prerequisites for submission.  
   - *Applicability:* Required for product-orion acceptance, as these outputs were included in the final available_outputs list.  
   - *Evidence:* The trajectory completed these steps, but the submission failed, indicating additional unmet requirements (e.g., missing `tune_unit` or `package_unit`).  

**Unresolved Cases:**  
- **Missing Outputs for Acceptance:** The terminal failure (`publication_rejected`) suggests the product-orion acceptance rule requires outputs beyond `assemble_unit` and `calibrate_bench`. Possible candidates: `tune_unit` or `package_unit`, which were not executed in the trajectory.  
- **Irrelevance of `form_core`:** While the treated core was pre-existing, the trajectory included `form_core`. This could be an error or a rule-specific exception (e.g., if `form_core` is required for downstream steps not observed here).  

**Alternative Explanations for Failure:**  
- The submission might have failed due to incomplete packaging (`package_unit`) or tuning (`tune_unit`), which are not explicitly tied to the rejection in the trajectory.  
- The `finish_work_order` tool might require all outputs in the product-orion acceptance rule (e.g., including `package_unit`), which were not fulfilled.  

**Key Takeaway:**  
Avoid redundant steps (e.g., `form_core` when `treat_core` is present) and verify all outputs in the product-orion acceptance rule before submission. The trajectory’s failure highlights the need to align completed operations with the target’s exact requirements.
