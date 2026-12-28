---
name: dependency-w09-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To produce the "treated core output," first inspect the workpiece to confirm no prior processing has occurred. Then execute the `treat_core` operation to generate `output:treat_core`. After successful processing, inspect again to verify the output is available, and submit via `finish_work_order` to complete the work order.  

**Supported Rules:**  
- `treat_core` produces `output:treat_core` when no prerequisites are missing.  
- `finish_work_order` is applicable once `output:treat_core` is confirmed in `available_outputs`.  
- Inspection (`inspect`) confirms operational success and available outputs.  

**Untested Possibility:**  
Could additional steps (e.g., `form_core` or `shape_joint`) be required for the treated core? The trajectory rules this out, as the target is directly achieved by `treat_core` alone.  

**Alternative Explanation:**  
The work order’s target is explicitly tied to `output:treat_core`, so no other operations are needed. The two `inspect` steps are procedural to validate state changes, not to infer missing prerequisites.  

**Unresolved Case:**  
If `treat_core` fails, the workpiece is scrapped, but the trajectory shows no such failure. The success of `treat_core` is confirmed by the terminal `task_success: true`.
