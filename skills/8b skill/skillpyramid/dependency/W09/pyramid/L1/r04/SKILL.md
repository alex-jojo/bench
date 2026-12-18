---
name: dependency-w09-r04
description: |
  Direct Shaping from Activated Joint using shared tool execution pattern
---

### Direct Shaping from Activated Joint  
**Purpose**  
Execute the `shape_joint` tool directly when prerequisites are confirmed via inspection, producing `output:shape_joint` without intermediate steps.  

**When to Use**  
- When `output:activate_joint` is confirmed in `available_outputs` via inspection.  
- For work orders explicitly targeting `output:shape_joint` with no additional dependencies.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` containing `output:activate_joint`.  
- The target output `output:shape_joint` must be explicitly defined in the work order.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: `output:activate_joint` is confirmed | provides: direct tool execution]  
2. Re-inspect to confirm availability of `output:shape_joint`.  
3. Submit via `finish_work_order` for local targets.  

**Verification**  
- Confirm `output:shape_joint` is in `available_outputs` after execution.  
- Ensure no prerequisites are missing, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: Applies only when `output:activate_joint` is explicitly confirmed.  
- **No Redundancy**: Avoid use if prerequisites are unverified.  
- **Tool-Specific**: Only valid for `shape_joint` in this context.  

**Output**  
- `output:shape_joint` produced directly by `shape_joint`, ready for reuse or submission.
