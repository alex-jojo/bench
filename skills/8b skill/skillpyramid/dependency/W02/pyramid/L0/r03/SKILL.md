---
name: dependency-w02-r03
description: |
  Provisional Skill: Completing a Local Order via Direct Output Production
---

### Provisional Skill: Completing a Local Order via Direct Output Production  
**Supported Rules:**  
1. **Inspection First:** Begin with `inspect` to confirm starting conditions (no outputs available, as observed in the trajectory).  
2. **Direct Tool Use:** If the target output (e.g., `output:activate_joint`) is producible by a single tool (e.g., `activate_joint`), execute it immediately without intermediate steps.  
3. **Post-Processing Inspection:** Re-inspect to verify the output is available (`available_outputs` includes the target).  
4. **Submission:** Use `finish_work_order` to submit the completed target, as the workpiece meets the local order’s acceptance rule (only the required output is needed).  

**Applicability:**  
This sequence applies to local orders where the target output is directly producible by a single tool and no additional dependencies (e.g., calibration, assembly) are required.  

**Unresolved Cases:**  
- **Alternative Tools:** If multiple tools could produce the target (e.g., `shape_joint` vs. `activate_joint`), the evidence here rules out alternatives since `activate_joint` was sufficient.  
- **Complex Dependencies:** This does not establish a rule for orders requiring multiple steps (e.g., `form_core` → `treat_core` → `assemble_unit`).  
- **Resource Constraints:** The example uses 2 work units (1 for `activate_joint`, 1 for submission), but efficiency varies based on remaining calls and resource availability.  

**Caveats:**  
- A single successful trajectory cannot confirm an "always" rule (e.g., `activate_joint` might fail in other contexts).  
- Other orders may require intermediate steps (e.g., calibration) or parallel operations, which this skill does not address.  

**Observed Steps:**  
- `inspect` → `activate_joint` → `inspect` → `finish_work_order` completed the task in 4 calls, meeting the target with minimal steps.
