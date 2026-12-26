# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver one qualified product by executing core formation, joint shaping/activation, calibration, assembly, tuning, packaging, and final delivery in sequence.

## Possible Strategies
Execute core formation (`form_core`), joint shaping (`shape_joint`) and activation (`activate_joint`), calibration (`calibrate_bench`), assembly (`assemble_unit`), tuning (`tune_unit`), packaging (`package_unit`), and final delivery (`deliver`) in sequence. Verify outputs after each step using `inspect`.

## Retrieved Lessons
- **Core Preparation**: `form_core` and `treat_core` must precede `assemble_unit` (from `sequential-processing-product-luma`).
- **Joint Activation**: `activate_joint` and `shape_joint` are prerequisites for assembly (from `product-luma-assembly`).
- **Direct Execution**: Use atomic tool execution for each step (from `direct-tool-execution`).
- **Submission**: Use `deliver` for final delivery instead of `finish_work_order` as per task-specific submission tool.

## Execution Checklist
1. Run `form_core` to produce `output:form_core`  
2. Run `treat_core` to produce `output:treat_core`  
3. Run `shape_joint` to produce `output:shape_joint`  
4. Run `activate_joint` to produce `output:activate_joint`  
5. Run `calibrate_bench` to produce `output:calibrate_bench`  
6. Run `assemble_unit` to produce `output:assemble_unit`  
7. Run `tune_unit` to produce `output:tune_unit`  
8. Run `package_unit` to produce `output:package_unit`  
9. Inspect `available_outputs` to confirm all required outputs are present  
10. Run `deliver` to submit the final product  

## Cautions
- Missing steps permanently discard the workpiece  
- Work units are consumed per tool execution (24 units available)  
- Submission requires all outputs in the acceptance rule  
- `inspect` must verify outputs before proceeding to delivery  
- Do not repeat completed operations or skip prerequisites  
- Use `inspect` after each tool execution to track progress  
- Ensure remaining calls (32) are sufficient for all steps  

Current observations and environment feedback always override this skill.