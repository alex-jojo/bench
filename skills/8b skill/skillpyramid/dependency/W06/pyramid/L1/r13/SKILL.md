---
name: dependency-w06-r13
description: |
  Provisional Skill: Assembly-Station Output Requirements with Direct Execution
---

### Provisional Skill: Assembly-Station Output Requirements with Direct Execution  
**Supported Rules**:  
- To produce `output:assemble_unit`, the following must be completed:  
  1. [reuse skill: direct-tool-execution | when: calibrate_bench prerequisites met | provides: calibrated fixture]  
  2. [reuse skill: direct-tool-execution | when: form_core prerequisites met | provides: formed core]  
  3. [reuse skill: direct-tool-execution | when: treat_core prerequisites met | provides: treated core]  
  4. `shape_joint` and `activate_joint` (already present in starting stock).  

**Applicability**:  
- This rule applies to work orders targeting `output:assemble_unit` where starting stock includes shaped and activated joints.  
- The sequence `calibrate_bench → form_core → treat_core → assemble_unit` is critical to avoid missing prerequisites.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `treat_core` be optional if `form_core` is skipped? The trajectory’s failure rules out this possibility, as `treat_core` was performed but `form_core` was missing.  
- **Alternative Explanation**: The `assemble_unit` acceptance rule might implicitly require `calibrate_bench` and `form_core`, but the tool description does not explicitly state this. The terminal cause ("missing_processing_prerequisite") confirms `form_core` was unmet.  

**Observations**:  
- The trajectory failed at `assemble_unit` due to a missing prerequisite, likely `form_core`.  
- `treat_core` was completed but did not resolve the failure, suggesting it is not a direct prerequisite for assembly.  
- `calibrate_bench` and `shape_joint/activate_joint` were sufficient for partial progress but insufficient alone.  

**Caveats**:  
- A single example cannot confirm that `form_core` is always required. Further testing is needed to validate this dependency.  
- The tool `assemble_unit`’s acceptance rule may vary across instances, but this trajectory’s failure provides a strong indication of the required sequence.
