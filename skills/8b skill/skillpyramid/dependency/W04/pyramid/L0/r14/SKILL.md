---
name: dependency-w04-r14
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency

**Supported Rules:**  
- **Required Inputs for `assemble_unit`:** The `assemble_unit` tool requires the outputs `form_core`, `treat_core`, and `calibrate_bench` to be completed before execution. These are inferred from the trajectory's failure at step 6, where the candidate was voided due to a missing prerequisite despite these steps being completed earlier.  
- **Independent Operations:** Steps like `tune_unit`, `activate_joint`, and `package_unit` are not prerequisites for `assemble_unit` in this context, as they were executed but did not resolve the failure.  

**Observations:**  
- The trajectory failed at step 6 when attempting `assemble_unit`, indicating a missing prerequisite even after completing `form_core`, `treat_core`, and `calibrate_bench`.  
- The `assemble_unit` tool’s acceptance rule likely requires all three of these outputs, but the failure suggests an untested dependency (e.g., a specific order or additional input).  

**Unresolved Cases:**  
- **Untested Possibility:** The `assemble_unit` might require an additional output not yet identified (e.g., `shape_joint` or `tune_unit`).  
- **Evidence Rules Out:** The completion of `form_core`, `treat_core`, and `calibrate_bench` alone is insufficient, implying a missing or misordered dependency.  

**Preserved Alternatives:**  
- The failure could stem from an unobserved prerequisite (e.g., a resource constraint or a hidden rule in the acceptance criteria).  
- The order of operations might matter, as the `assemble_unit` could depend on intermediate steps not explicitly listed in the tool’s description.  

**Action Guidance:**  
Before attempting `assemble_unit`, verify the completion of `form_core`, `treat_core`, and `calibrate_bench`, and ensure no other hidden prerequisites are unmet. Reorder or add steps as needed, but avoid redundant processing to conserve work units.
