# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by assembling, tuning, and packaging pre-existing core and joint components.

## Possible Strategies
1. Confirm pre-existing core/joint components are available via inspection
2. Assemble unit from formed core and shaped joint
3. Tune the assembled unit
4. Package the tuned unit
5. Submit for delivery

## Retrieved Lessons
- **Core and joint availability**: The treated core, shaped joint, formed core, and activated joint are already present in starting_stock (dependency-w01-r08, dependency-w01-r07)
- **Assembly dependency**: assemble_unit requires formed_core and shaped_joint (dependency-w01-r05)
- **Tuning necessity**: tune_unit is a mandatory post-assembly step (dependency-w01-r07)
- **Delivery submission**: deliver tool is used for final submission (dependency-w01-r08)

## Execution Checklist
1. **Confirm components**: Use `inspect` to verify presence of `treated_core`, `shaped_joint`, `formed_core`, and `activated_joint` in starting_stock
2. **Assemble unit**: Execute `assemble_unit` (requires `formed_core` and `shaped_joint`) to produce `output:assemble_unit`
3. **Tune unit**: Execute `tune_unit` (requires `output:assemble_unit`) to produce `output:tune_unit`
4. **Package unit**: Execute `package_unit` (requires `output:tune_unit`) to produce `output:package_unit`
5. **Submit delivery**: Execute `deliver` to submit the final product for delivery acceptance

## Cautions
- Ensure all required outputs are present before submission
- Do not repeat completed operations (single-use constraint)
- Failed processing steps will scrap the workpiece
- The `deliver` tool is the only valid submission method for this task
Current observations and environment feedback always override this skill.