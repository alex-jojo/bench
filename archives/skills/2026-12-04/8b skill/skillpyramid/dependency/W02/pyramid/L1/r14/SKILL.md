---
name: dependency-w02-r14
description: |
  Assembles unit with validated prerequisite dependencies using sequential validation
---

### Assemble Unit with Dependency Validation  
**Supported Rules:**  
- To produce `output:assemble_unit`, the following outputs must be completed: `output:activate_joint`, `output:calibrate_bench`, `output:form_core`, and `output:treat_core`.  
- These steps are independent but require sequential validation before assembly.  

**Observations:**  
- The trajectory successfully completed `activate_joint`, `calibrate_bench`, and `form_core` before attempting `assemble_unit`.  
- Failure of `assemble_unit` (due to "missing_processing_prerequisite") indicates unobserved dependencies or resource constraints.  

**Unresolved Cases:**  
- **Untested Possibility:** The `assemble_unit` tool may require an intermediate step (e.g., `tune_unit` or `shape_joint`) not accounted for in the current evidence.  
- **Evidence Rules Out:** The failure does not invalidate the necessity of the listed outputs; instead, it highlights unmet prerequisites not captured by observed steps.  

**Alternative Explanations:**  
- The `treat_core` output from starting stock may not be compatible with `form_core`, requiring further processing.  
- The `assemble_unit` tool might depend on a resource (e.g., `work_units` or `release_candidates`) not tracked in the trajectory.  

**Workflow:**  
1. [reuse skill: sequential-prerequisite-validation | when: validate prerequisites | provides: dependency enforcement]  
2. Execute `assemble_unit` only after confirmed prerequisite outputs are available  
3. Use inspection to verify `available_outputs` before proceeding  

**Verification:**  
- Confirm prerequisite outputs are validated through dependency enforcement  
- Ensure `assemble_unit` execution occurs only after validation  
- Validate submission tool alignment with acceptance rules  

**Constraints / Guardrails:**  
- **Strict Order Enforcement:** Prerequisite validation prevents parallel execution  
- **Premature Submission:** Submitting without complete outputs results in rejection  
- **Dynamic Dependencies:** Acceptance rules may require additional outputs beyond the sequence  
- **Resource Management:** Work units are consumed per operation and cannot be reused  

**Output:**  
A validated assembly output `output:assemble_unit` meeting the target's acceptance criteria, ready for submission
