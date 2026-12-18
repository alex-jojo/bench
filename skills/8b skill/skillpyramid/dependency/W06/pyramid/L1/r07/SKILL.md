---
name: dependency-w06-r07
description: |
  Provisional Skill: Tuning-Station Output Production with Direct Tool Execution
---

### Provisional Skill: Tuning-Station Output Production with Direct Tool Execution  
**Supported Rules:**  
1. **Dependency Chain:** To produce `output:tune_unit`, execute the following steps:  
   - [reuse skill: direct-tool-execution | when: shape_joint is needed and activate_joint is in starting_stock | provides: output:shape_joint]  
   - [reuse skill: direct-tool-execution | when: calibrate_bench is needed and form_core is in starting_stock | provides: output:calibrate_bench]  
   - [reuse skill: direct-tool-execution | when: tune_unit is needed and all prerequisites are met | provides: output:tune_unit]  

2. **Submission Rule:** Use `finish_work_order` after all required outputs are available.  

**Observations:**  
- The trajectory confirms that the sequence of operations (shape_joint → calibrate_bench → tune_unit) successfully generates the required `output:tune_unit` when starting stock includes `output:activate_joint`, `output:form_core`, and `output:treat_core`.  
- The `inspect` tool validates intermediate outputs (e.g., `output:shape_joint`, `output:calibrate_bench`) as prerequisites for subsequent steps.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `assemble_unit` be omitted if its outputs are already present? The evidence here rules this out, as the starting stock did not include `output:assemble_unit`.  
- **Alternative Explanation:** The `tune_unit` step might depend on additional hidden constraints (e.g., resource availability or tool order), but the trajectory does not provide evidence to confirm or refute this.  

**Applicability:** This skill applies to work orders targeting `output:tune_unit` with the same starting stock configuration. It cannot be generalized to cases where starting stock differs or where dependencies are altered.
