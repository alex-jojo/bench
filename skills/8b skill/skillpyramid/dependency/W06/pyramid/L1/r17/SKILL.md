---
name: dependency-w06-r17
description: |
  Provisional Skill: Tuning-Station Prerequisite Dependency with Joint Shaping Reuse
---

### Provisional Skill: Tuning-Station Prerequisite Dependency with Joint Shaping Reuse  
**Supported Rule:** The `tune_unit` tool requires the `calibrate_bench` output as a prerequisite.  
**Applicability:** This rule applies when the `tune_unit` tool is executed in a work order where the `calibrate_bench` output has not been produced.  
**Observations:**  
- The trajectory failed at step 5 when attempting `tune_unit`, with the terminal cause "missing_processing_prerequisite."  
- Prior steps completed `form_core`, `activate_joint`, `shape_joint`, and `assemble_unit`, but `calibrate_bench` was not executed.  
- The starting stock included the `treat_core` output, but `calibrate_bench` was not part of the initial inputs.  

**Untested Possibility:**  
- The `tune_unit` might require additional outputs beyond `calibrate_bench` (e.g., `package_unit` or `inspect`).  

**Evidence Rules Out:**  
- The failure was explicitly attributed to a missing prerequisite, not insufficient resources or incorrect outputs.  
- The `tune_unit` tool’s description does not list inputs, but the observed failure implies a dependency on `calibrate_bench`.  

**Alternative Explanations:**  
- The `tune_unit` could depend on an unlisted output (e.g., `inspect` results or a hidden intermediate step).  
- The `calibrate_bench` might not be strictly required, but its absence coincided with the failure.  

**Conclusion:**  
The trajectory demonstrates that `tune_unit` cannot be executed without `calibrate_bench`, but further validation is needed to confirm this dependency in other contexts.

## Workflow
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]
2. Execute the `calibrate_bench` tool to generate `output:calibrate_bench`.
3. Execute the `tune_unit` tool to generate `output:tune_unit`.
