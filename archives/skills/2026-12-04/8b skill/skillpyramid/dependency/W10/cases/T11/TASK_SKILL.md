# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially processing core components, joints, and assembly steps using available starting stock.

## Possible Strategies
1. Confirm availability of `form_core` and `treat_core` from starting stock
2. Process joint activation and shaping using available cores
3. Assemble unit with formed core and shaped joint
4. Calibrate bench before tuning unit
5. Package final product before delivery

## Retrieved Lessons
- Use `direct-tool-application` for tools with inputs in starting_stock
- Follow sequential processing order for delivery acceptance
- Ensure all prerequisites are met before each processing step

## Execution Checklist
1. **Inspect** to confirm `form_core` and `treat_core` are in `starting_stock`
2. **Run `activate_joint`** using `treat_core` as input
3. **Run `shape_joint`** using `form_core` as input
4. **Run `assemble_unit`** with `form_core` and `shape_joint` outputs
5. **Run `calibrate_bench`** to prepare tuning station
6. **Run `tune_unit`** with `assemble_unit` output and calibration
7. **Run `package_unit`** to prepare for delivery
8. **Deliver** the final product using `deliver` tool

## Cautions
- Ensure all prerequisites are met before each step (e.g., `calibrate_bench` before `tune_unit`)
- Avoid repeating completed operations to prevent workpiece scrap
- Verify all required outputs are in `available_outputs` before submission
- Use `inspect` to confirm availability of inputs for each tool
- Monitor remaining calls and work units to optimize resource usage

Current observations and environment feedback always override this skill.