---
name: dependency-w09-r01
description: |
  Execute treat_core tool via direct-tool-execution when prerequisites are confirmed via inspection.
---

### Provisional Skill: Direct Treated Core Production  
**Purpose**  
Produce `output:treat_core` by reusing the `direct-tool-execution` skill for direct tool execution when prerequisites are confirmed via inspection.  

**When to Use**  
- When the target output is explicitly `output:treat_core` and all prerequisites are already fulfilled.  
- When no intermediate steps (e.g., calibration, assembly) are required by the acceptance rule.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` showing all prerequisites for `treat_core` are met.  
- The work order explicitly requires `output:treat_core` as the target.  

**Workflow**  
1. **Inspect** the workpiece to verify prerequisites for `treat_core` are satisfied.  
2. **Reuse** [reuse skill: direct-tool-execution | when: target is treat_core | provides: direct tool execution]  
3. **Submit** via `finish_work_order` for local targets or `deliver` for product delivery.  

**Verification**  
- Confirm `output:treat_core` appears in `available_outputs` after execution.  
- Ensure no missing prerequisites, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: Only valid when prerequisites are explicitly confirmed via inspection.  
- **No Redundancy**: Avoid reuse if prerequisites are unverified to prevent `missing_processing_prerequisite` errors.  
- **Tool-Specific**: Only applicable for `treat_core` as defined in the work order.  

**Output**  
- The `output:treat_core` produced directly by the `treat_core` tool, ready for reuse or submission.
