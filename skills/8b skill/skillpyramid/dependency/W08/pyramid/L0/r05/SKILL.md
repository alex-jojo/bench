---
name: dependency-w08-r05
description: |
  Provisional Skill: Assembly-Station Output Production Sequence
---

### Provisional Skill: Assembly-Station Output Production Sequence  
**Supported Rules**:  
1. **Prerequisite Chain**: To produce `output:assemble_unit`, the following steps must be completed in order:  
   - `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`.  
   - These steps ensure all required inputs for assembly are met (treated core, formed core, activated and shaped joints).  
2. **Submission Rule**: After completing `assemble_unit`, use `finish_work_order` to submit the deliverable.  
3. **Resource Management**: Each step consumes 1 work unit, leaving 19 units remaining after assembly.  

**Observations**:  
- The trajectory confirms that the sequence above completes the target output (`output:assemble_unit`) in 5 processing steps and 1 submission step (total 6 calls).  
- No alternative paths (e.g., omitting `treat_core` or reordering `activate_joint`/`shape_joint`) were tested, so their validity remains untested.  
- The evidence rules out skipping steps like `form_core` or `shape_joint`, as their outputs are explicitly listed in `available_outputs` before `assemble_unit`.  

**Unresolved Cases**:  
- Could `calibrate_bench` or `package_unit` be optional in other workflows? The evidence does not address this.  
- Is the order of `activate_joint` and `shape_joint` strictly required, or could they be swapped? The trajectory’s success does not confirm or deny this.  

**Applicability**: Valid for work orders requiring `output:assemble_unit` as the target, provided starting stock includes unprocessed core and joint materials.
