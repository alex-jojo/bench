---
name: dependency-w06-r05
description: |
  Provisional Skill: Assembly-Station Output Production with Reused Joint Shaping
---

### Provisional Skill: Assembly-Station Output Production with Reused Joint Shaping  
**Supported Rules**:  
- To produce `output:assemble_unit`, the following steps must be executed in sequence:  
  1. [reuse skill: reuse-shape-joint | when: activate_joint available | provides: shape_joint]  
  2. **`form_core`** (independent of other steps).  
  3. **`treat_core`** (independent of other steps).  
  4. **`assemble_unit`** (requires `output:activate_joint` and outputs the target).  
- **Submission**: Use `finish_work_order` after `assemble_unit` is completed.  

**Observations**:  
- The trajectory confirms that reusing `reuse-shape-joint` followed by `form_core`, `treat_core`, and `assemble_unit` in sequence successfully meets the target requirement (`output:assemble_unit`).  
- The starting stock already includes `output:activate_joint`, which is a prerequisite for `assemble_unit` and enables the reused `reuse-shape-joint` operation.  
- The sequence does not require `calibrate_bench` or `tune_unit`, which are untested possibilities in this context.  

**Unresolved Cases**:  
- Alternative explanations (e.g., omitting `form_core` or `treat_core`) are not ruled out by this single example.  
- The necessity of `shape_joint` for `assemble_unit` is inferred but not explicitly validated by the trajectory.  

**Applicability**:  
This skill applies to work orders requiring `output:assemble_unit` where `output:activate_joint` is pre-present. Independent steps like `form_core` and `treat_core` may be optional but were part of the successful path in this case.
