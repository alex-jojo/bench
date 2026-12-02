# Product-Luma Assembly with Sequential Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially validating prerequisites from available core and joint outputs, ensuring minimal processing steps.

## Possible Strategies
1. Use pre-existing treated core, formed core, and activated joint from starting_stock.
2. Execute required processing steps in dependency order: assemble_unit → tune_unit → package_unit.
3. Validate each step via inspection before proceeding.
4. Submit final product using `finish_work_order` once all required outputs are achieved.

## Retrieved Lessons
- **dependency-w02-r05**: Product-Luma requires `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `finish_work_order`, but starting_stock already includes `form_core`, `treat_core`, and `activate_joint`, eliminating redundant steps.
- **dependency-w02-r10**: Sequential execution is critical; missing steps like `calibrate_bench` or `shape_joint` would fail acceptance rules.
- **dependency-w02-r04**: Direct shaping from `activate_joint` is valid, but this task skips it due to pre-existing `form_core`.

## Execution Checklist
1. **Verify Prerequisites**: Confirm `form_core`, `treat_core`, and `activate_joint` are present via `inspect`.  
2. **Assemble Unit**: Run `assemble_unit` using formed core and activated joint.  
3. **Tune Unit**: Execute `tune_unit` on the assembled output.  
4. **Package Unit**: Run `package_unit` on the tuned output.  
5. **Final Inspection**: Use `inspect` to confirm all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are available.  
6. **Submit**: Use `finish_work_order` to complete the task.  

## Cautions
- **Missing Prerequisites**: If any step fails due to missing outputs, the workpiece is scrapped.  
- **Order Sensitivity**: Rearranging steps (e.g., packaging before tuning) causes prerequisite failures.  
- **Resource Limits**: 24 work units are available; optimize steps to avoid exceeding limits.  
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence.  

Current observations and environment feedback always override this skill.