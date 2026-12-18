---
name: calibrate-bench-prerequisites
description: |
  Ensure `calibrate_bench` can be executed by delegating to direct tool execution when prerequisites are confirmed.
---

### Calibrate Bench Prerequisites with Direct Execution  
**Purpose**  
Delegate to `direct-tool-execution` to execute `calibrate_bench` when prerequisites are confirmed via inspection.  

**When to Use**  
- When `calibrate_bench` is required and prerequisites (e.g., `shape_joint`, `tune_unit`) are confirmed via inspection.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes all prerequisites for `calibrate_bench`.  
- The target output `output:calibrate_bench` must be explicitly defined in the work order.  

**Workflow**  
1. **[reuse skill: direct-tool-execution | when: prerequisites confirmed | provides: direct tool execution]**  

**Verification**  
- Confirm `output:calibrate_bench` is in `available_outputs` after execution.  
- Ensure prerequisites are explicitly confirmed via inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: This rule applies only when prerequisites are explicitly confirmed via inspection.  
- **No Redundancy**: Avoid executing this skill if prerequisites are unverified, as it may fail with `missing_processing_prerequisite`.  
- **Tool-Specific**: The target tool must be explicitly defined (`calibrate_bench`).  

**Output**  
- The `calibrate_bench` output produced directly by the tool, ready for reuse or submission.
