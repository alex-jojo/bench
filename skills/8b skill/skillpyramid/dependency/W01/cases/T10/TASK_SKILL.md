# Produce and Deliver Qualified Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a product delivery task by executing sequential processing steps to transform starting materials into a deliverable product, ensuring all required outputs are completed before submission.

## Possible Strategies
1. Calibrate the bench to produce a calibrated fixture
2. Form the core using the supplied treated core
3. Activate the joint
4. Shape the joint
5. Assemble the unit using the treated core and activated joint
6. Tune the unit with the calibrated fixture
7. Package the unit
8. Submit for delivery using the deliver tool

## Retrieved Lessons
- Use direct-single-output-processing for steps with no prerequisites
- Follow sequential processing order from dependency-w01-r05 for core/joint operations
- Include packaging as required by dependency-w01-r20 for delivery
- Verify all outputs are available before submission

## Execution Checklist
- [ ] Use `calibrate_bench` to produce calibrated fixture (requires no prerequisites)
- [ ] Use `form_core` to produce formed core (requires treated core from starting stock)
- [ ] Use `activate_joint` to produce activated joint (no prerequisites)
- [ ] Use `shape_joint` to produce shaped joint (no prerequisites)
- [ ] Use `assemble_unit` to produce assembly-station output (requires treated core and activated joint)
- [ ] Use `tune_unit` to produce tuning-station output (requires calibrated fixture)
- [ ] Use `package_unit` to produce packaging-station output (no prerequisites)
- [ ] Inspect to confirm all outputs are available in `available_outputs`
- [ ] Use `deliver` to submit the completed product for delivery acceptance

## Cautions
- Work units are limited (24 available) - 7 steps will consume 7 units
- Do not repeat completed operations
- Verify prerequisites for each processing step
- Monitor remaining calls (32 available)
- Ensure all 8 required outputs (form_core, activate_joint, shape_joint, assemble_unit, tune_unit, calibrate_bench, package_unit, treat_core) are available before submission
- The treated core from starting_stock eliminates the need for `treat_core` processing
Current observations and environment feedback always override this skill.