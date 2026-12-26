# Sequential Core-Processing for Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output (`output:assemble_unit`) by sequentially processing the treated core through core-forming, joint-shaping, and joint-activation stages.

## Possible Strategies
Follow the standardized core-processing sequence: form_core → activate_joint → shape_joint → assemble_unit. Leverage the pre-existing treated core from starting stock and ensure all required outputs are generated in order.

## Retrieved Lessons
- **sequential-core-processing-workflow**: Standardized sequence of core-processing steps for product assembly.
- **sequential-core-processing-schema**: Framework for sequential tool-use in core-processing workflows.
- **dependency-w06-r05**: Validated sequence of steps to produce `assemble_unit` using `treat_core`, `form_core`, `shape_joint`, and `assemble_unit`.

## Execution Checklist
1. **form_core**: Run the core-forming station using the treated core from starting stock. This produces the formed core output.
2. **activate_joint**: Run the joint-activation station to generate the activated joint output.
3. **shape_joint**: Run the joint-shaping station using the activated joint output from step 2.
4. **assemble_unit**: Run the assembly station using the formed core (from step 1), shaped joint (from step 3), and activated joint (from step 2) to produce the assembly-station output.
5. **finish_work_order**: Submit the assembled product via `finish_work_order` to complete the work order.

## Cautions
- Ensure all core-processing steps are performed in order; missing any step will invalidate the assembly output.
- Monitor work units and remaining calls to avoid over-consumption (each processing step costs 1 work unit).
- Do not repeat completed operations, as this permanently scraps the workpiece.
- Verify that all required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`) are present in `available_outputs` before submission.