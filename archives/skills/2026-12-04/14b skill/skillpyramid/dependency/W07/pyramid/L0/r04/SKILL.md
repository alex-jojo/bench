---
name: dependency-w07-r04
description: |
  Provisional Skill: Direct Shaping of Pre-Activated Joint
---

### Provisional Skill: Direct Shaping of Pre-Activated Joint

**Supported Rule**:  
If the *activated joint output* is present in the starting stock, the *shape_joint* tool can be applied directly to produce the *shaped joint output* without requiring intermediate steps like calibration, core treatment, or assembly.

**Applicability**:  
- **Observed Conditions**: The starting stock included `output:activate_joint`, and executing `shape_joint` immediately generated `output:shape_joint` (confirmed via inspection).  
- **Resource Efficiency**: This path used 2 calls (1 for shaping, 1 for submission) and 1 work unit, meeting the "fewest calls" objective.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether other tools (e.g., `calibrate_bench`, `treat_core`) are required if the starting stock lacks `output:activate_joint` or if the joint is not pre-activated.  
- **Evidence-Ruled-Out Cases**: The trajectory confirms that `calibrate_bench`, `treat_core`, and `assemble_unit` are unnecessary for this specific target (`output:shape_joint`) when the prerequisite `output:activate_joint` is already present.  

**Alternative Explanations**:  
- The `inspect` step after shaping confirmed no errors, but does not rule out scenarios where additional steps might be required for different starting stocks or acceptance rules.  

**Preserved Dependencies**:  
- `output:activate_joint` is a required input for `shape_joint` (implied by the starting stock and successful execution).  
- Submission via `finish_work_order` is valid once `output:shape_joint` is available.
