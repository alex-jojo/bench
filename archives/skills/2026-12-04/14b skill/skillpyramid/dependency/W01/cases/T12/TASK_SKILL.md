# Product-Luma Assembly Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential product assembly for product-luma requiring interdependent outputs in fixed order, leveraging pre-existing core and fixture outputs.

## Possible Strategies
Follow the sequential-product-assembly-schema pattern, prioritizing missing outputs based on dependency-w01-r05 workflow while avoiding redundant operations per dependency-w01-r18 cautions.

## Retrieved Lessons
- sequential-product-assembly-schema: Confirms interdependent output requirements for core, joints, calibration, and assembly
- dependency-w01-r18: Highlights that core treatment and calibration alone are insufficient for product-luma acceptance
- dependency-w01-r05: Establishes that product-luma requires form_core, activate_joint, shape_joint, and assemble_unit in sequence

## Execution Checklist
1. **Verify Starting Stock**: Use `inspect` to confirm availability of pre-existing outputs: `output:form_core`, `output:calibrate_bench`, `output:activate_joint`, and `output:treat_core`
2. **Identify Missing Outputs**: Check for presence of `output:shape_joint` and `output:assemble_unit` via inspection
3. **Execute Shape Joint**: If `output:shape_joint` is missing, run `shape_joint` (costs 1 work unit, 1 call)
4. **Execute Assembly**: If `output:assemble_unit` is missing, run `assemble_unit` (costs 1 work unit, 1 call)
5. **Confirm Completion**: Use `inspect` to verify all required outputs for product-luma are present
6. **Submit Product**: Use `finish_work_order` to complete the work order (costs 0 work units, 1 call)

## Cautions
- Avoid re-running completed operations like `form_core` or `treat_core` which would scrap the workpiece
- Ensure work_units (currently 24) are sufficient for required steps (max 2 steps needed)
- Validate all product-luma acceptance criteria are met before submission
- Do not assume packaging or tuning steps are required for product-luma unless explicitly confirmed

Current observations and environment feedback always override this skill.