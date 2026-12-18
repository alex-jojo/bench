---
name: dependency-w09-r13
description: |
  Skill: Assembly Prerequisite Dependency with Direct Tool Execution
---

### Skill: Assembly Prerequisite Dependency with Direct Tool Execution  
**Purpose**  
Ensure `assemble_unit` is executed directly when its prerequisites (`form_core` and `treat_core`) are confirmed via inspection, leveraging the shared direct-tool-execution pattern.  

**When to Use**  
- When `assemble_unit` is the target output and both `form_core` and `treat_core` are confirmed in `available_outputs`.  
- When no intermediate steps (e.g., calibration or shaping) are mandated by the acceptance rule.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes `form_core` and `treat_core`.  
- The work order explicitly requires `output:assemble_unit`.  

**Workflow**  
1. **Inspect** the workpiece to verify `form_core` and `treat_core` are present in `available_outputs`.  
2. [reuse skill: direct-tool-execution | when: form_core and treat_core are confirmed | provides: direct execution of assemble_unit]  
3. **Re-inspect** to confirm `assemble_unit` is now available.  
4. **Submit** via `finish_work_order` for local targets or `deliver` for product delivery.  

**Verification**  
- Confirm `assemble_unit` is in `available_outputs` after execution.  
- Ensure no prerequisites are missing, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: This rule applies only when `form_core` and `treat_core` are explicitly confirmed via inspection.  
- **No Redundancy**: Avoid executing this skill if prerequisites are unverified, as it may fail with `missing_processing_prerequisite`.  
- **Tool-Specific**: The target tool must be `assemble_unit`.  

**Output**  
- The `output:assemble_unit` produced directly by the tool, ready for reuse or submission.
