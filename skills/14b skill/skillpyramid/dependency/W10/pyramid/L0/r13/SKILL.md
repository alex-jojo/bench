---
name: dependency-w10-r13
description: |
  Provisional Skill: Assemble-Unit Prerequisites
---

### Provisional Skill: Assemble-Unit Prerequisites  
**Observed Rule**: To produce `output:assemble_unit`, the workpiece must have completed `output:activate_joint`, `output:shape_joint`, and `output:treat_core` in sequence.  
**Applicability**: These steps were executed in the trajectory, but the final `assemble_unit` attempt failed due to a "missing_processing_prerequisite." This indicates that while the listed outputs were present, additional untested dependencies (e.g., `form_core`, `calibrate_bench`, or resource constraints) may be required.  

**Evidence**:  
- The trajectory completed `activate_joint` → `shape_joint` → `treat_core` before attempting `assemble_unit`, but the latter failed irreversibly.  
- The terminal cause explicitly states "missing_processing_prerequisite," ruling out the possibility that the listed outputs alone suffice.  

**Unresolved Cases**:  
- Alternative explanations include untested dependencies (e.g., `form_core` or `calibrate_bench` not being completed) or resource exhaustion (though 20 work units remained).  
- A single example cannot confirm whether other sequences (e.g., reordering steps) might resolve the prerequisite issue.  

**Preserved Alternatives**:  
- The failure does not rule out the possibility that `assemble_unit` could succeed with different prior processing or additional inputs.  
- The necessity of `treat_core` is supported by its presence in the available outputs before the failure.  

**Actionable Insight**: Future attempts must verify whether `assemble_unit` requires outputs beyond `activate_joint`, `shape_joint`, and `treat_core`, or if resource allocation (e.g., work_units) was mismanaged.
