---
name: dependency-w12-r13
description: |
  Provisional Skill: Assembly-Station Output Dependency Chain with Direct Tool Execution
---

### Provisional Skill: Assembly-Station Output Dependency Chain with Direct Tool Execution

**Supported Rules:**  
To produce the `output:assemble_unit`, the following inputs must be completed in sequence:  
1. [reuse skill: direct-tool-execution | when: shape_joint | provides: shaped joint]  
2. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrated fixture]  
3. [reuse skill: direct-tool-execution | when: tune_unit | provides: tuning-station output]  
4. [reuse skill: direct-tool-execution | when: treat_core | provides: treated core]  
5. [reuse skill: direct-tool-execution | when: activate_joint | provides: activated joint]  

**Applicability:**  
This sequence is required for the `assemble_unit` tool to execute successfully. The trajectory demonstrates that missing any of these prerequisites (e.g., `treat_core` or `calibrate_bench`) results in a failed attempt to produce `assemble_unit`.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `assemble_unit` accept a subset of these inputs (e.g., `activate_joint` and `shape_joint` alone)? The evidence does not confirm this.  
- **Evidence Rules Out:** Attempting `assemble_unit` without all five prerequisites (e.g., skipping `treat_core`) leads to a `missing_processing_prerequisite` failure, as observed in the terminal cause.  

**Observations:**  
- The trajectory’s failure occurred at step 5, where `assemble_unit` was attempted despite incomplete prerequisites.  
- The `treat_core` step (step 4) and others were completed, but the required inputs for `assemble_unit` were not fully met.  
- The starting stock included `activate_joint`, but additional processing steps were necessary.  

**Alternative Explanations:**  
- The order of processing might matter (e.g., `treat_core` must precede `assemble_unit`).  
- The `calibrate_bench` or `tune_unit` outputs might be implicitly required by `assemble_unit`, even if not explicitly listed in its tool description.
