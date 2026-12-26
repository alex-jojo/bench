---
name: dependency-w10-r12
description: |
  Provisional Skill: Shaped Joint Production with Direct Tool Application
---

### Provisional Skill: Shaped Joint Production with Direct Tool Application  
**Supported Rules:**  
- To produce `output:shape_joint`, the following prerequisites must be met:  
  1. `output:form_core` (core-formed) must be available.  
  2. `output:assemble_unit` (assembled unit) must be available.  
  3. Additional unobserved prerequisites (e.g., `calibrate_bench`, `activate_joint`, or `treat_core`) may be required.  

**Applicability:**  
- This rule applies to work orders targeting `output:shape_joint`.  
- The sequence `form_core → assemble_unit → shape_joint` is valid if all dependencies are fulfilled.  

**Unresolved Cases:**  
- The trajectory failed at `shape_joint` due to a **missing prerequisite** (terminal cause: `missing_processing_prerequisite`).  
- **Untested possibility**: The `shape_joint` tool may require `calibrate_bench` or `activate_joint` as inputs, which were not executed in the failed attempt.  
- **Evidence rules out**: The failure was not due to the absence of `treat_core` (already present in starting stock) or `form_core` (produced in step 1).  

**Preserved Alternatives:**  
- The exact missing prerequisite remains undetermined.  
- The `assemble_unit` step may or may not be required, as it was completed but not explicitly linked to `shape_joint` in the rules.  

**Observations:**  
- The failed `shape_joint` step confirms that **not all prerequisites were met**, but the specific missing step cannot be identified from the given data.  
- The `form_core` and `assemble_unit` steps were completed without errors, indicating they are valid but insufficient on their own.

## Workflow  
1. **Inspect** to confirm `output:form_core` and `output:assemble_unit` are available in `available_outputs`.  
2. [reuse skill: direct-tool-application | when: `form_core` is in starting_stock | provides: direct tool application for `shape_joint`]  
3. **Reinspect** to verify `output:shape_joint` is in `available_outputs`.  
4. **Submit** via `finish_work_order` for local targets or `deliver` for product/delivery orders.
