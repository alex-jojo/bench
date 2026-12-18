---
name: dependency-w09-r16
description: |
  Produce `output:tune_unit` by reusing direct tool execution when prerequisites are confirmed via inspection.
---

### Tuning-Station Output Dependency with Direct Execution  
**Purpose**  
Produce `output:tune_unit` by reusing the direct tool execution pattern when prerequisites are confirmed via inspection.  

**When to Use**  
- When `output:tune_unit` is required and prerequisites (`assemble_unit`, `shape_joint`, `form_core`) are confirmed via inspection.  
- When no additional intermediate steps (e.g., calibration, packaging) are mandated by the acceptance rule.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes `assemble_unit`, `shape_joint`, and `form_core`.  
- The target output `output:tune_unit` must be explicitly defined in the work order.  

**Workflow**  
1. **Inspect** the workpiece to verify all prerequisites for the `tune_unit` tool are met.  
2. [reuse skill: direct-tool-execution | when: prerequisites confirmed via inspect | provides: direct tool execution]  
3. **Submit** via `finish_work_order` for local targets or `deliver` for product delivery.  

**Verification**  
- Confirm `output:tune_unit` appears in `available_outputs` after direct-tool-execution.  
- Ensure no prerequisites are missing, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: This rule applies only when prerequisites are explicitly confirmed via inspection.  
- **No Redundancy**: Avoid executing this skill if prerequisites are unverified, as it may fail with `missing_processing_prerequisite`.  
- **Tool-Specific**: The target tool (`tune_unit`) must be explicitly defined.  

**Output**  
- The `output:tune_unit` produced directly by the tool, ready for reuse or submission.
