# Product Delivery Workflow with Prerequisite Reuse

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute intermediate steps required to produce a deliverable product, assuming foundational `output:form_core` and `output:assemble_unit` are provided by prerequisite processing.

## Possible Strategies
Leverage existing activated joint, complete core formation/treatment, assemble, package, and deliver using minimal processing steps while respecting single-use constraints

## Retrieved Lessons
- **dependency-w10-r08**: Confirmed that deliver requires activate_joint, shape_joint, calibrate_bench, tune_unit, and package_unit outputs
- **core-formation-and-assembly-prerequisites**: Foundation core and assembly outputs are required for product workflows
- **dependency-w10-r20**: Assembly and calibration steps are necessary prerequisites for delivery

## Execution Checklist
1. Confirm `output:activate_joint` is present in starting stock (already provided)
2. Run `shape_joint` to produce `output:shape_joint`
3. Run `calibrate_bench` to produce `output:calibrate_bench`
4. Run `tune_unit` to produce `output:tune_unit`
5. Run `package_unit` to produce `output:package_unit`
6. Verify all required outputs are present in available_outputs
7. Submit via `deliver` tool when all delivery acceptance criteria are met

## Cautions
- Avoid repeating completed operations which would scrap the workpiece
- Verify work unit availability before committing to processing steps
- Ensure all delivery acceptance rules are satisfied before final submission

Current observations and environment feedback always override this skill.