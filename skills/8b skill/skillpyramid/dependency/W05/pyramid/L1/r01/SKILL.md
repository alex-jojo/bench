---
name: dependency-w05-r01
description: |
  Direct Treated Core Production via Reused Core Formation
---

### Provisional Skill: Direct Treated Core Production via Reused Core Formation  
**Supported Rules:**  
- **Target-specific processing:** For a work order requiring `output:treat_core`, the `treat-core-formation` skill produces the required output via its delegated `treat_core` tool.  
- **Inspection confirmation:** After processing `treat_core`, an inspection step (`inspect`) confirms the output is available and valid.  
- **Submission via `finish_work_order`:** Once `output:treat_core` is available, the `finish_work_order` tool is the correct submission method for this target.  

**Applicability:**  
This rule applies only to work orders explicitly targeting `output:treat_core` with no additional outputs required (e.g., no packaging or assembly steps).  

**Unresolved Cases:**  
- **Alternative paths:** The trajectory does not test whether other sequences (e.g., `form_core` → `treat_core`) could also achieve the goal.  
- **Resource constraints:** The example uses 2 work units (treatment and submission), but efficiency might vary with different starting resources.  

**Evidence-Ruled Out:**  
- Steps like `calibrate_bench` or `assemble_unit` are unnecessary for this specific target.  
- Repeating `treat_core` or using `deliver` instead of `finish_work_order` would fail due to incorrect submission tools or missing outputs.  

**Preserved Alternatives:**  
- If the target required additional outputs (e.g., packaging), this skill would not apply.  
- Other tools (e.g., `shape_joint`) might be relevant in different contexts not observed here.

## Workflow
1. [reuse skill: treat-core-formation | when: treat_core required | provides: treated core]  
2. Perform `inspect` to confirm output availability and validate processing.  
3. Use `finish_work_order` to submit `output:treat_core` if no further steps are required.
