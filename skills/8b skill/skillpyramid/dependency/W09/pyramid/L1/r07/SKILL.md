---
name: dependency-w09-r07
description: |
  Produce the `output:tune_unit` by reusing direct tool execution for required operations when prerequisites are confirmed.
---

### Provisional Skill: Tuning-Station Output Production with Direct Tool Execution  
**Purpose**  
Produce the `output:tune_unit` by reusing the direct tool execution pattern for required operations when prerequisites are confirmed.  

**When to Use**  
- When the target output `output:tune_unit` is required and all prerequisites are confirmed via inspection.  
- When intermediate steps like calibration or joint shaping are optional or already fulfilled.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes all prerequisites for the tools in the tuning workflow.  
- The target output `output:tune_unit` must be explicitly defined in the work order.  

**Workflow**  
1. **Inspect** the workpiece to verify all prerequisites for the tuning workflow are met.  
2. **[reuse skill: direct-tool-execution | when: prerequisites for activate_joint are met | provides: activate_joint]**  
3. **[reuse skill: direct-tool-execution | when: prerequisites for shape_joint are met | provides: shape_joint]**  
4. **[reuse skill: direct-tool-execution | when: prerequisites for calibrate_bench are met | provides: calibrate_bench]**  
5. **[reuse skill: direct-tool-execution | when: prerequisites for tune_unit are met | provides: tune_unit]**  
6. **Submit** via `finish_work_order` for local targets or `deliver` for product delivery.  

**Verification**  
- Confirm all required outputs (`activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`) are in `available_outputs` after execution.  
- Ensure no prerequisites are missing, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: This rule applies only when prerequisites are explicitly confirmed via inspection.  
- **No Redundancy**: Avoid executing this skill if prerequisites are unverified, as it may fail with `missing_processing_prerequisite`.  
- **Tool-Specific**: The target tools must be explicitly defined (e.g., `activate_joint`, `tune_unit`).  

**Output**  
- The `output:tune_unit` produced directly by the tuning station, ready for reuse or submission.
