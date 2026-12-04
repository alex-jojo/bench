# Product Assembly and Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product Assembly and Delivery with foundational core/assembly prerequisites, joint activation/shaping, bench calibration, unit tuning, packaging, and delivery submission.

## Possible Strategies
Sequence core formation, joint activation/shaping, bench calibration, unit tuning, packaging, and delivery while reusing intermediate outputs and adhering to single-use processing constraints.

## Retrieved Lessons
- **core-formation-and-assembly-prerequisites**: Establishes foundational processing sequence for core and assembly components
- **dependency-w10-r08**: Demonstrates delivery workflow with prerequisite reuse patterns (activate_joint, shape_joint, calibrate_bench, tune_unit, package_unit)
- **dependency-w10-r20**: Provides calibration and assembly workflow integration

## Execution Checklist
1. [Reuse core-formation-and-assembly-prerequisites] to ensure `output:form_core` and `output:assemble_unit` are available
2. Run `activate_joint` tool to produce `output:activate_joint`
3. Run `shape_joint` tool to produce `output:shape_joint`
4. Run `calibrate_bench` tool to produce `output:calibrate_bench`
5. Run `tune_unit` tool to produce `output:tune_unit`
6. Run `package_unit` tool to produce `output:package_unit`
7. Submit via `deliver` tool to complete delivery

Verify:
- All required outputs (`output:form_core`, `output:assemble_unit`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are present in `available_outputs`
- No work-unit exhaustion or irreversible failures occurred
- `deliver` tool successfully submitted product

## Cautions
- Strict single-use processing constraints: Repeating completed operations will scrap the workpiece
- Resource tracking: Ensure remaining work_units (24) and calls (32) are sufficient for full workflow
- Delivery submission must only occur after all acceptance rules are satisfied (all required outputs must be present)
- Avoid skipping steps or reordering independent operations without explicit testing

Current observations and environment feedback always override this skill.