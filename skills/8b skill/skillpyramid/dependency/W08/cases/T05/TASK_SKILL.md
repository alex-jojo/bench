# Calibrated Fixture Production via Sequential Assembly and Calibration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:calibrate_bench` by sequentially assembling the unit and calibrating the bench, ensuring all prerequisites are met.

## Possible Strategies
1. **Core Formation**: Run `form_core` to generate the required `output:form_core` (prerequisite for `assemble_unit`).  
2. **Joint Shaping**: Use the pre-existing `output:activate_joint` (from starting stock) with `shape_joint` to produce `output:shape_joint`.  
3. **Unit Assembly**: Execute `assemble_unit` using `form_core`, `shape_joint`, and `activate_joint` to generate `output:assemble_unit`.  
4. **Bench Calibration**: Run `calibrate_bench` on the assembled unit to produce `output:calibrate_bench`.  
5. **Submission**: Use `finish_work_order` to submit the calibrated fixture for acceptance.

## Retrieved Lessons
- **Dependency Chain**: `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` (from `dependency-w08-r06`).  
- **Resource Efficiency**: Each step consumes 1 work unit (total 4 steps, 4 work units used; 24 → 20 remaining).  
- **Submission Tool**: `finish_work_order` is valid for local orders requiring `output:calibrate_bench` (from `dependency-w08-r06`).  

## Execution Checklist
- **Check Starting Stock**: Confirm `output:activate_joint` and `output:treat_core` are present (from task instruction).  
- **Run `form_core`**: Produce `output:form_core` (required for `assemble_unit`).  
- **Run `shape_joint`**: Use `output:activate_joint` to generate `output:shape_joint`.  
- **Run `assemble_unit`**: Combine `form_core`, `shape_joint`, and `activate_joint` to create `output:assemble_unit`.  
- **Run `calibrate_bench`**: Use `assemble_unit` output to generate `output:calibrate_bench`.  
- **Submit with `finish_work_order`**: Validate completion and end the work order.  

## Cautions
- **Missing Steps**: Skipping `form_core` or `shape_joint` will fail `assemble_unit` and subsequent steps.  
- **Resource Limits**: Ensure sufficient work units (minimum 4 required for this workflow).  
- **Submission Tool**: Use `finish_work_order` exclusively for local orders; `deliver` is invalid for this target.  
- **Prerequisite Order**: Reordering steps (e.g., `calibrate_bench` before `assemble_unit`) will cause permanent failure.  

Current observations and environment feedback always override this skill.