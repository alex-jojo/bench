---
name: dependency-w08-r12
description: |
  Provisional Skill: Shaped Joint Output Dependency with Calibration Reuse
---

### Provisional Skill: Shaped Joint Output Dependency with Calibration Reuse

**Observed Conditions & Supported Rules**  
The trajectory establishes that attempting to execute `shape_joint` without prior completion of `activate_joint` resulted in irreversible failure (`candidate_void`). This implies a dependency: **`shape_joint` requires `activate_joint` as a prerequisite**. The workpiece was scrapped due to missing processing prerequisites, confirming that `activate_joint` was not performed before `shape_joint`.

**Untested Possibilities**  
- Alternative dependencies (e.g., `treat_core` or `form_core` as prerequisites for `shape_joint`) remain untested. The failure could also stem from missing inputs unrelated to `activate_joint`, though `treat_core` was present in starting_stock and `form_core` was completed.  
- The system’s fixed acceptance rules for `output:shape_joint` are not explicitly defined in the context, leaving room for other unobserved dependencies.

**Unresolved Cases**  
- The exact input requirements for `shape_joint` are not specified in the tool descriptions. While `activate_joint` is a plausible prerequisite based on failure, this cannot be confirmed as an absolute rule from a single example.  
- Reordering operations (e.g., `activate_joint` before `shape_joint`) might resolve the issue, but this remains unverified.  

**Actionable Insight**  
To produce `output:shape_joint`, ensure `activate_joint` is completed first. However, this is a provisional inference from this instance and requires validation in future tasks. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
