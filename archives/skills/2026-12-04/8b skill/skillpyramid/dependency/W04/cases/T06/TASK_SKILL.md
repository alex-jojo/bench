# Product Delivery Sequence with Pre-Existing Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using pre-existing treated core, tuning-station output, and calibrated fixture, completing all required processing steps in optimal order.

## Possible Strategies
1. Confirm pre-existing outputs: treated_core (from starting_stock), tuning_station (from starting_stock), calibrated_fixture (from starting_stock)
2. Execute missing processing steps in this order: activate_joint → shape_joint → tune_unit → assemble_unit
3. Verify all deliverable outputs are complete via inspect
4. Submit for delivery using the deliver tool

## Retrieved Lessons
- **dependency-w04-r20**: Deliver requires all outputs except calibrated_fixture (already present). Must confirm activate_joint, shape_joint, tune_unit, assemble_unit outputs.
- **dependency-w04-r11**: Form_core requires calibrated_fixture (already present) and core preparation sequence (already fulfilled via starting_stock treated_core).
- **dependency-w04-r16**: Packaging_station is not required for delivery in this configuration but may be optional.

## Execution Checklist
- [ ] Confirm starting_stock contains: treated_core, tuning_station, calibrated_fixture
- [ ] Execute `activate_joint` to produce `output:activate_joint`
- [ ] Execute `shape_joint` using `output:activate_joint` to produce `output:shape_joint`
- [ ] Execute `tune_unit` to produce `output:tune_unit`
- [ ] Execute `assemble_unit` with `output:shape_joint` to produce `output:assemble_unit`
- [ ] Use `inspect` to verify all outputs (activate_joint, shape_joint, tune_unit, assemble_unit) are available
- [ ] Call `deliver` when all required outputs are confirmed

## Cautions
- Do not execute `package_unit` unless explicitly required by inspection results
- Ensure all processing steps complete before submission to avoid missing_processing_prerequisite errors
- Monitor remaining_work_units (24 available) for resource allocation
- If `deliver` fails, verify all outputs are present and consider adding `package_unit` as a potential missing step

Current observations and environment feedback always override this skill.