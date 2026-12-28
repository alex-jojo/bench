---
name: dependency-w11-r02
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To produce the **formed core output**, first inspect the workpiece to confirm the presence of the **treated core** (from starting stock). Execute the `form_core` tool to generate the required output. After successful processing, inspect again to verify completion. Submit via `finish_work_order` to finalize the deliverable.  

**Observed Rules:**  
1. **Prerequisite Check:** The `form_core` tool requires the **treated core** (already present in starting stock).  
2. **Single-Step Execution:** `form_core` is directly applicable when its input is available, bypassing unnecessary intermediate steps (e.g., joint shaping, packaging).  
3. **Inspection as Verification:** Post-processing inspection confirms completion of `form_core` before submission.  

**Untested Possibility:**  
Could alternative workflows (e.g., calibrating the bench first) be valid for this task? The trajectory does not include such steps, and the success of the direct path suggests these are redundant.  

**Evidence-Ruled-Out Cases:**  
- No need for `tune_unit` or `package_unit` since the target is purely the **formed core**.  
- Repeating `form_core` after completion is invalid (single-use processing).  

**Alternative Explanations:**  
- The `inspect` step might also validate resource availability (e.g., work units) but is not critical here.  
- The `finish_work_order` submission is legally valid because the required output (`form_core`) is fully achieved.  

**Key Dependency:**  
The success hinges on the direct execution of `form_core` when the treated core is available, with inspection as a mandatory verification step.
