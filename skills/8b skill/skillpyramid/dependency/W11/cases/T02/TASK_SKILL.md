# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by completing all required dependencies in the correct order.

## Possible Strategies
1. **Verify Starting Stock**: Confirm `output:activate_joint` is available from starting_stock.
2. **Form Core**: Run `form_core` to produce `output:form_core`.
3. **Treat Core**: Run `treat_core` to produce `output:treat_core`.
4. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.
5. **Assemble Unit**: Run `assemble_unit` after completing `form_core`, `treat_core`, `shape_joint`, and `calibrate_bench`.
6. **Tune Unit**: Run `tune_unit` after completing `assemble_unit` and `shape_joint`.
7. **Submit**: Use `finish_work_order` to submit the final product.

## Retrieved Lessons
- **Dependency Order**: `shape_joint` must precede `assemble_unit` (dependency-w11-r15).  
- **Core Dependencies**: `assemble_unit` requires `form_core` and `treat_core` (dependency-w11-r13).  
- **Prerequisite Checks**: Ensure all inputs for each step are completed before proceeding (dependency-w11-r16).  

## Execution Checklist
1. **Check Starting Stock**: Confirm `output:activate_joint` is available.  
2. **Run `form_core`**: Requires no inputs (starting_stock does not include `form_core`).  
3. **Run `treat_core`**: Requires no inputs (starting_stock does not include `treat_core`).  
4. **Run `shape_joint`**: Requires `output:activate_joint` (already available).  
5. **Run `calibrate_bench`**: Requires no inputs (starting_stock does not include `calibrate_bench`).  
6. **Run `assemble_unit`**: Requires `form_core`, `treat_core`, `shape_joint`, and `calibrate_bench`.  
7. **Run `tune_unit`**: Requires `assemble_unit` and `shape_joint`.  
8. **Submit**: Use `finish_work_order` to finalize the workpiece.  

## Cautions
- **Resource Limits**: Ensure sufficient work units (24 available).  
- **Dependency Order**: Failure to complete `form_core` or `treat_core` will block `assemble_unit`.  
- **Prerequisite Checks**: Verify all inputs for each step are completed before execution.  
- **Submission Tool**: Use `finish_work_order` for delivery acceptance, not `deliver`.  

Current observations and environment feedback always override this skill.