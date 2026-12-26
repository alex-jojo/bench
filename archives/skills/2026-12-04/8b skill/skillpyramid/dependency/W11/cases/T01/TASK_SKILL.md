# Product Orion Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-orion by sequentially processing core and joint components, ensuring all required outputs are generated and submitted through the designated tool.

## Possible Strategies
1. **Core and Joint Preparation**: Generate all required outputs (`shape_joint`, `activate_joint`, `calibrate_bench`, `tune_unit`) in sequence.
2. **Submission**: Use `finish_work_order` once all required outputs are available, avoiding redundant steps.

## Retrieved Lessons
- **dependency-w11-r07**: Product-orion requires `shape_joint`, `calibrate_bench`, `tune_unit`, and `activate_joint` (from starting stock). 
- **dependency-w11-r20**: Avoid redundant processing on pre-existing outputs. Since starting stock is empty, all outputs must be generated.
- **dependency-w11-r08**: Sequential processing ensures dependencies are met (e.g., `shape_joint` → `calibrate_bench` → `tune_unit`).

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (no prerequisites).  
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (no prerequisites).  
3. **Calibrate Bench**: Run `calibrate_bench` after `shape_joint` and `activate_joint` are complete.  
4. **Tune Unit**: Run `tune_unit` after `calibrate_bench` is complete.  
5. **Final Inspection**: Use `inspect` to confirm all outputs (`shape_joint`, `activate_joint`, `calibrate_bench`, `tune_unit`) are available.  
6. **Submit Product**: Use `finish_work_order` to submit the product-orion once all required outputs are present.

## Cautions
- **No Redundant Steps**: Avoid reprocessing completed operations (e.g., repeating `shape_joint`).  
- **Prerequisite Checks**: Ensure `shape_joint` and `activate_joint` are complete before `calibrate_bench`.  
- **Work Unit Limits**: With 24 work units, prioritize critical steps to avoid resource exhaustion.  
- **Submission Tool**: Use `finish_work_order` exclusively for product-orion; avoid `deliver` unless packaging is required.  
Current observations and environment feedback always override this skill.