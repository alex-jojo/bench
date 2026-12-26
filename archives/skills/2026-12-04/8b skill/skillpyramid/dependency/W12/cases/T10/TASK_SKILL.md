# Product Delivery Workflow with Treated Core Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core processing steps in dependency order, leveraging the pre-existing treated core stock to minimize operations while ensuring all required outputs for delivery are produced.

## Possible Strategies
1. **Calibrate Bench**: Use `treat_core` in starting stock to directly execute `calibrate_bench` (dependency-w12-r14)
2. **Form Core**: Directly execute `form_core` from `treat_core` (dependency-w12-r02)
3. **Activate Joint**: Execute `activate_joint` to enable joint shaping (dependency-w12-r04)
4. **Shape Joint**: Use `activate_joint` output to produce `shape_joint`
5. **Assemble Unit**: Combine `form_core` and `shape_joint` with treated core (product-orion workflow)
6. **Tune Unit**: Ensure functional alignment before final assembly
7. **Package Unit**: Prepare product for delivery
8. **Deliver**: Submit final product using `deliver` tool

## Retrieved Lessons
- **Calibration Dependency**: `calibrate_bench` requires `treat_core` (dependency-w12-r14)
- **Core Formation**: `form_core` can be directly executed from `treat_core` (dependency-w12-r02)
- **Joint Processing**: `shape_joint` requires `activate_joint` (dependency-w12-r04)
- **Assembly Requirements**: `assemble_unit` needs both `form_core` and `shape_joint` (product-orion workflow)
- **Tuning Necessity**: `tune_unit` must precede assembly (product-orion workflow)

## Execution Checklist
1. **Inspect** workpiece to confirm `treat_core` is present in starting stock
2. [execute] `calibrate_bench` (direct execution from `treat_core`)
3. [execute] `form_core` (direct execution from `treat_core`)
4. [execute] `activate_joint` (no prerequisites required)
5. [execute] `shape_joint` (requires `activate_joint` output)
6. [execute] `assemble_unit` (requires `form_core` and `shape_joint`)
7. [execute] `tune_unit` (functional alignment requirement)
8. [execute] `package_unit` (final preparation for delivery)
9. [execute] `deliver` (submit for delivery acceptance)

## Cautions
- Requires `treat_core` to be present in starting stock
- Must execute `calibrate_bench` before core formation
- `assemble_unit` depends on both `form_core` and `shape_joint`
- Insufficient work units may prevent completion
- Submission requires all acceptance rule outputs to be available
- Cannot skip `tune_unit` without risking assembly quality
Current observations and environment feedback always override this skill.