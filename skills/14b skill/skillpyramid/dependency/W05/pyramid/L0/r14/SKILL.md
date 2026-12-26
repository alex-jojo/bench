---
name: dependency-w05-r14
description: |
  Provisional Skill: Assembly-Station Prerequisite Dependency
---

### Provisional Skill: Assembly-Station Prerequisite Dependency

**Observed Rule**:  
To produce `output:assemble_unit`, the `shape_joint` output (not `activate_joint`) must be completed before assembly. The trajectory shows that attempting `assemble_unit` after `activate_joint` failed due to a "missing_processing_prerequisite," implying the assembly station requires the *shaped* joint (not activated) as an input.

**Applicability**:  
- **Required Inputs**: Based on the failure, `assemble_unit` likely depends on `output:shape_joint` (not `output:activate_joint`) and possibly other preprocessed components (e.g., `treat_core`, `calibrate_bench`).  
- **Execution Order**: `shape_joint` must precede `assemble_unit`, and `calibrate_bench` may be a prerequisite for other steps but not directly for assembly.  

**Unresolved Cases**:  
- The exact input requirements for `assemble_unit` are not explicitly documented in the tool definitions. While the trajectory rules out `activate_joint` as a valid input, alternative explanations (e.g., missing `treat_core`, insufficient work units) cannot be definitively excluded without further evidence.  
- The role of `form_core` in the assembly process remains unclear, as it was present in the starting stock but not explicitly used in the failed attempt.  

**Preserved Alternatives**:  
- The failure could stem from a missing dependency beyond `shape_joint` (e.g., an uncalibrated fixture or incomplete core treatment).  
- Reordering operations (e.g., calibrating the bench after shaping the joint) might resolve the issue if the calibration is a prerequisite for assembly.  

**Actionable Insight**:  
Prioritize completing `shape_joint` before attempting `assemble_unit`, and verify all required inputs via inspection to avoid irreversible failures.
