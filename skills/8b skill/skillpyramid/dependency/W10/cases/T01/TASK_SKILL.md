# Product-Vela Sequential Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by executing prerequisite steps in a specific sequence, leveraging direct tool application for pre-supplied inputs and ensuring all required outputs are fulfilled before submission.

## Possible Strategies
1. **Pre-Inspection**: Confirm `activate_joint` and `treat_core` are in `starting_stock` using `inspect`.
2. **Direct Tool Application**: Use `activate_joint` and `treat_core` directly as they are pre-supplied.
3. **Core Formation**: Run `form_core` to produce the formed core.
4. **Joint Shaping**: Run `shape_joint` to produce the shaped joint.
5. **Assembly**: Execute `assemble_unit` after core and joint outputs are available.
6. **Calibration**: Run `calibrate_bench` to ensure tuning station readiness.
7. **Tuning**: Run `tune_unit` using assembled unit and calibration.
8. **Packaging**: Run `package_unit` to prepare for delivery.
9. **Submission**: Use `finish_work_order` to submit the completed product-vela.

## Retrieved Lessons
- **Direct Tool Application**: Use `activate_joint` and `treat_core` directly as they are in `starting_stock` (from `dependency-w10-r06` and `direct-tool-application`).
- **Sequential Processing**: Follow the fixed order of core formation, joint shaping, assembly, calibration, and tuning (from `sequential-processing-product-delivery`).
- **Submission Requirements**: Use `finish_work_order` for product-vela as it meets the acceptance rule (from `dependency-w10-r06`).

## Execution Checklist
1. **Inspect** to confirm `activate_joint` and `treat_core` are in `starting_stock`.
2. **Run `activate_joint`** directly (input available in `starting_stock`).
3. **Run `treat_core`** directly (input available in `starting_stock`).
4. **Run `form_core`** to produce `form_core` output.
5. **Run `shape_joint`** to produce `shape_joint` output.
6. **Run `assemble_unit`** using `form_core` and `shape_joint` outputs.
7. **Run `calibrate_bench`** to ensure tuning station readiness.
8. **Run `tune_unit`** using `assemble_unit` output and calibration.
9. **Run `package_unit`** to prepare for delivery.
10. **Submit** via `finish_work_order` when all required outputs (`assemble_unit`, `calibrate_bench`, `package_unit`) are in `available_outputs`.

## Cautions
- **Prerequisite Order**: Ensure `form_core` and `shape_joint` are completed before `assemble_unit` (from `dependency-w10-r09`).
- **Calibration Dependency**: `calibrate_bench` is required before `tune_unit` (from `dependency-w10-r09`).
- **Work Unit Limits**: Monitor remaining work units (starting with 24) to avoid premature exhaustion.
- **Submission Validity**: Only submit via `finish_work_order` after all required outputs are fulfilled (from `dependency-w10-r06`).

Current observations and environment feedback always override this skill.