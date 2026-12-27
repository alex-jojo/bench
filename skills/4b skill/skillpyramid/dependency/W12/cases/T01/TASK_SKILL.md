# Produce Product-orion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A procedural pattern for executing a series of tool-based operations in a fixed order to meet product-orion acceptance criteria, ensuring each step's output is required for the next.

## Possible Strategies
Follow the dependency chain of core formation, joint activation, assembly, shaping, calibration, tuning, and final submission to meet product-orion acceptance criteria. Use `inspect` to verify outputs and ensure no missing prerequisites.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Stepwise workflow structuring for product assembly.
- **dependency-w12-r05**: Focus on core formation, assembly, activation, shaping, calibration, and tuning for product-orion.
- **dependency-w12-r06**: Resource management (work units, release candidates) is critical for sequential steps.

## Execution Checklist
1. **form_core**: Run the core-forming station to produce `output:form_core` (no prerequisites).
2. **assemble_unit**: Run the assembly station to produce `output:assemble_unit` (requires `form_core`).
3. **activate_joint**: Run the joint-activation station to produce `output:activate_joint` (requires `assemble_unit`).
4. **shape_joint**: Run the joint-shaping station to produce `output:shape_joint` (requires `activate_joint`).
5. **calibrate_bench**: Run fixture calibration to produce `output:calibrate_bench` (requires `shape_joint`).
6. **tune_unit**: Run the tuning station to produce `output:tune_unit` (requires `calibrate_bench`).
7. **finish_work_order**: Submit the completed product for acceptance and end the work order (requires all prior outputs).

## Cautions
- Avoid repeating operations; each step is single-use.
- Ensure all prerequisite outputs are present before proceeding.
- Monitor work_units and release_candidates to prevent resource exhaustion.
- Use `inspect` to verify outputs and confirm no missing prerequisites.
- If any step fails, the workpiece is permanently invalidated.

Current observations and environment feedback always override this skill.