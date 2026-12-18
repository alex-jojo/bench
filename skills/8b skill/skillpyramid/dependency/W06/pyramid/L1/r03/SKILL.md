---
name: dependency-w06-r03
description: |
  Produce activated joint output by reusing the direct-tool-execution atomic capability for direct output production.
---

### Provisional Skill: Activated Joint Production  
**Supported Rules:**  
1. [reuse skill: direct-tool-execution | when: prerequisites met | provides: direct output production] to generate `output:activate_joint`.  
2. Perform initial inspection (`inspect`) to confirm workpiece state before processing.  
3. Use `finish_work_order` for submission once `output:activate_joint` is available.  

**Applicability:**  
- Valid for work orders requiring `output:activate_joint` as the sole deliverable.  
- Assumes no conflicting dependencies (e.g., calibration or core-forming steps) are mandated by the target rule.  

**Unresolved Cases:**  
- Does not test indirect production via other tools (e.g., `shape_joint`).  
- Uses 2 calls (optimal path) by leveraging shared atomic capability.  

**Evidence Rules Out:**  
- Repeating `activate_joint` or using calibration tools is unnecessary for this task.  

**Preserved Alternatives:**  
- If the target required additional outputs (e.g., packaging or tuning), further steps would be needed. This skill assumes the target is strictly `output:activate_joint`.
