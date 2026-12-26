# Product Delivery Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-delivery workflow for qualified products requiring sequential processing steps with output dependencies

## Possible Strategies
Execute sequential tool operations to complete product assembly and packaging, leveraging existing treated core output while adhering to resource constraints

## Retrieved Lessons
- **dependency-w01-r01**: Direct treatment for treated core output execution pattern (form_core required when treated_core is present)
- **dependency-w01-r09**: Product assembly sequence validation (form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit)
- **modular-manufacturing-workflow**: Sequential tool execution with output dependencies (core processing → joint preparation → assembly → calibration → tuning → packaging)

## Execution Checklist
1. [Inspect] Verify starting_stock contains treated_core output
2. [Form Core] Execute form_core to generate required output (consumes 1 work unit)
3. [Shape Joint] Execute shape_joint (consumes 1 work unit)
4. [Assemble Unit] Execute assemble_unit (consumes 1 work unit)
5. [Calibrate Bench] Execute calibrate_bench (consumes 1 work unit)
6. [Tune Unit] Execute tune_unit (consumes 1 work unit)
7. [Package Unit] Execute package_unit (consumes 1 work unit)
8. [Deliver] Submit product using deliver tool when all required outputs are available

## Cautions
- Avoid redundant processing of already completed steps (repeats scrap workpiece)
- Ensure work_units are sufficient for required operations (minimum 6 units required for full sequence)
- Maintain correct order of operations to prevent scrapping (e.g., assemble_unit requires form_core and shape_joint outputs)
- Verify all required outputs are present in available_outputs before submission

Current observations and environment feedback always override this skill.