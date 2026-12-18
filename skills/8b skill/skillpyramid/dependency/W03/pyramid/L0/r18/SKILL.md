---
name: dependency-w03-r18
description: |
  Provisional Skill: **Complete All Required Outputs Before Submission**
---

### Provisional Skill: **Complete All Required Outputs Before Submission**  
**Supported Rules:**  
- A product or delivery order requires **all outputs in its acceptance rule** to be completed before submission.  
- Missing prerequisites (e.g., unprocessed steps) lead to **publication_rejected** terminal outcomes.  
- The `finish_work_order` tool must only be used when the workpiece meets the target, inferred via `inspect` or observed output completeness.  

**Observations Establish:**  
- The trajectory failed because `finish_work_order` was called prematurely, with incomplete outputs (e.g., `assemble_unit`, `shape_joint`, `package_unit` not completed).  
- The starting stock included `calibrate_bench`, but other steps (e.g., `form_core`, `treat_core`, `tune_unit`, `activate_joint`) were executed without verifying downstream dependencies.  

**Ruled Out:**  
- Submitting incomplete outputs (e.g., missing `assemble_unit` or `package_unit`) directly causes rejection.  
- Reordering steps (e.g., skipping `shape_joint` or `package_unit`) invalidates the product-solis acceptance rule.  

**Untested Possibilities:**  
- Alternative output dependencies (e.g., `assemble_unit` might require `shape_joint` or `treat_core` as prerequisites).  
- The `inspect` tool could resolve ambiguities about missing outputs, but it was not used in this trajectory.  

**Preserved Alternatives:**  
- The acceptance rule might include hidden dependencies (e.g., `package_unit` is mandatory).  
- The `publication_rejected` outcome could stem from resource exhaustion (e.g., work units) rather than incomplete outputs.  

**Key Constraint:**  
A single example (this trajectory) cannot confirm or deny rules about optional steps or alternative dependency chains. The evidence only confirms that **incomplete outputs invalidate submission**.
