# Product-Vela Acceptance Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by sequentially executing core formation, joint shaping/activation, assembly, tuning, and packaging, then submitting via `finish_work_order` when all required outputs are available.

## Possible Strategies
1. **Core Formation**: Execute `form_core` to create the formed core.
2. **Core Treatment**: Execute `treat_core` to treat the core.
3. **Joint Shaping**: Execute `shape_joint` after confirming `form_core` and `treat_core`.
4. **Joint Activation**: Execute `activate_joint` after confirming `shape_joint`.
5. **Unit Assembly**: Execute `assemble_unit` after confirming `shape_joint` and `treat_core`.
6. **Unit Tuning**: Execute `tune_unit` after confirming `assemble_unit`, `shape_joint`, and `calibrate_bench`.
7. **Packaging**: Execute `package_unit` after confirming `tune_unit`.
8. **Submission**: Call `finish_work_order` when all outputs are available.

## Retrieved Lessons
- **Direct Tool Execution**: Execute tools directly when prerequisites are confirmed via `inspect` (from `direct-tool-execution`).
- **Prerequisite Validation**: Confirm `form_core`, `treat_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` are available before proceeding.
- **Submission**: Use `finish_work_order` for product acceptance (from `dependency-w09-r06`).

## Execution Checklist
1. **Inspect** the workpiece to confirm no prior processing (starting_stock is empty).  
2. **Execute `form_core`** to produce `output:form_core`.  
3. **Inspect** to confirm `output:form_core` is available.  
4. **Execute `treat_core`** to produce `output:treat_core`.  
5. **Inspect** to confirm `output:treat_core` is available.  
6. **Execute `shape_joint`** after confirming `form_core` and `treat_core` are available.  
7. **Inspect** to confirm `output:shape_joint` is available.  
8. **Execute `activate_joint`** after confirming `shape_joint` is available.  
9. **Inspect** to confirm `output:activate_joint` is available.  
10. **Execute `assemble_unit`** after confirming `shape_joint` and `treat_core` are available.  
11. **Inspect** to confirm `output:assemble_unit` is available.  
12. **Execute `calibrate_bench`** after confirming `assemble_unit` is available.  
13. **Inspect** to confirm `output:calibrate_bench` is available.  
14. **Execute `tune_unit`** after confirming `assemble_unit`, `shape_joint`, and `calibrate_bench` are available.  
15. **Inspect** to confirm `output:tune_unit` is available.  
16. **Execute `package_unit`** after confirming `tune_unit` is available.  
17. **Inspect** to confirm `output:package_unit` is available.  
18. **Submit** via `finish_work_order` when all outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available.

## Cautions
- **Single-Use Processing**: Repeating a completed operation scraps the workpiece. Avoid redundant steps.  
- **Resource Limits**: 24 work units are available; ensure efficient use to avoid exceeding limits.  
- **Prerequisite Checks**: Always verify prerequisites via `inspect` before executing tools to prevent `missing_processing_prerequisite` errors.  
- **Submission Timing**: Only call `finish_work_order` when all required outputs are confirmed in `available_outputs`.  
Current observations and environment feedback always override this skill.