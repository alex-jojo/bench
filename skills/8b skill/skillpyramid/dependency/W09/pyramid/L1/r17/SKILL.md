---
name: dependency-w09-r17
description: |
  Execute package_unit after verifying tune_unit prerequisite via direct-tool-execution
---

### Execute Package Unit After Tuning  
**Purpose**  
Produce the packaging-station output by first ensuring the tuning-station output is available through direct execution.  

**When to Use**  
- When `output:tune_unit` is required as a prerequisite for `package_unit`.  
- When the workpiece contains `output:tune_unit` from prior processing.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes `output:tune_unit`.  
- The target output `output:package_unit` must be explicitly defined in the work order.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: `output:tune_unit` is confirmed | provides: direct tool execution]  
2. **Submit** via `finish_work_order` for local targets or `deliver` for product delivery.  

**Verification**  
- Confirm `output:package_unit` appears in `available_outputs` after execution.  
- Ensure `output:tune_unit` was present before invoking `package_unit`.  

**Constraints / Guardrails**  
- **Prerequisite Check**: This skill assumes `output:tune_unit` is already available; otherwise, it fails with `missing_processing_prerequisite`.  
- **Tool-Specific**: Only valid for `package_unit` when `output:tune_unit` is explicitly present.  

**Output**  
- The `output:package_unit` produced directly by the packaging station, ready for reuse or submission.
