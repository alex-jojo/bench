# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `output:assemble_unit` by executing required processing steps in sequence, using direct tool execution and leveraging the preexisting `output:treat_core` from starting_stock.

## Possible Strategies
1. Execute `shape_joint` to create the shaped joint (prerequisite for assembly).
2. Execute `activate_joint` to create the activated joint (prerequisite for assembly).
3. Execute `form_core` to create the formed core (required for assembly).
4. Execute `calibrate_bench` to create the calibrated fixture (required for assembly).
5. Execute `assemble_unit` to produce the final assembly-station output.

## Retrieved Lessons
- **dependency-w06-r13**: `assemble_unit` requires `calibrate_bench`, `form_core`, `treat_core`, and `shape_joint/activate_joint`. The starting_stock includes `treat_core`, so focus on completing the missing prerequisites.
- **dependency-w06-r05**: Reuse direct-tool-execution for prerequisite steps (`shape_joint`, `activate_joint`, `form_core`, `calibrate_bench`) before final assembly.
- **dependency-w06-r02**: Ensure `form_core` is executed when `treat_core` is already present in starting_stock.

## Execution Checklist
1. **Check starting_stock**: Confirm `output:treat_core` is available (already present).  
2. **Run `shape_joint`**: Use the joint-shaping station to produce `output:shape_joint`.  
3. **Run `activate_joint`**: Use the joint-activation station to produce `output:activate_joint`.  
4. **Run `form_core`**: Use the core-forming station to produce `output:form_core`.  
5. **Run `calibrate_bench`**: Use the fixture calibration station to produce `output:calibrate_bench`.  
6. **Run `assemble_unit`**: Use the assembly station to produce `output:assemble_unit`.  
7. **Submit via `finish_work_order`**: Validate `output:assemble_unit` is available and submit the work order.

## Cautions
- Ensure all prerequisites are completed before executing each step (e.g., `shape_joint` and `activate_joint` must be done before `assemble_unit`).  
- Do not skip `form_core` even though `treat_core` is present; it is a required prerequisite for assembly.  
- Use `inspect` to verify intermediate outputs (e.g., `output:shape_joint`, `output:form_core`) before proceeding.  
- Avoid repeating steps after success; processing is single-use and repeated calls will scrap the workpiece.  
- Monitor remaining work units and calls to ensure sufficient resources for all steps.