---
name: dependency-w04-r15
description: |
  Provisional Skill: Tuning-Station Output Dependency
---

### Provisional Skill: Tuning-Station Output Dependency  
**Supported Rules:**  
- To produce `output:tune_unit`, the workpiece must have `output:assemble_unit` and `output:treat_core` available. These are inferred from the trajectory's failure at step 5, where `tune_unit` was attempted despite prior completion of `assemble_unit` (step 4) and the presence of `treat_core` in starting stock.  
- The failure at step 5 (`terminal_cause: missing_processing_prerequisite`) rules out the possibility that `tune_unit` could be executed without these prerequisites.  

**Applicability:**  
This rule applies to work orders targeting `output:tune_unit` where `assemble_unit` and `treat_core` are required inputs. It assumes that other steps (e.g., `form_core`, `shape_joint`, `activate_joint`) are already fulfilled, as observed in the trajectory.  

**Unresolved Cases:**  
- The trajectory does not specify whether additional prerequisites (e.g., `calibrate_bench`, `package_unit`) are required for `tune_unit`. These remain untested possibilities.  
- The failure could also stem from unobserved dependencies (e.g., resource constraints or order-specific rules not documented in the context).  

**Preserved Alternatives:**  
- The failure might be due to an unlisted prerequisite (e.g., `calibrate_bench` or `package_unit`).  
- The `tune_unit` tool might require all outputs from prior steps (`form_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `treat_core`), but this is not definitively confirmed.  

**Observation Summary:**  
The trajectory demonstrates that `tune_unit` cannot be executed without `assemble_unit` and `treat_core`, but the exact full dependency list for `tune_unit` remains unresolved.
