# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-delivery task requiring sequential processing of assembly, calibration, tuning, and packaging steps after verifying pre-existing core outputs

## Possible Strategies
Follow modular manufacturing patterns with output dependencies: 
1. Verify pre-existing treated/formed core outputs
2. Execute assembly using formed core
3. Tune assembled unit
4. Package tuned unit
5. Submit for delivery

## Retrieved Lessons
- Assembly and calibration sequence requires shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit (dependency-w01-r08)
- Core outputs (treat_core, form_core) are prerequisites for assembly (modular-manufacturing-workflow)
- Direct tool execution is valid when no prerequisites are missing (dependency-w01-r01)

## Execution Checklist
1. [Inspect] Confirm availability of `output:treat_core` and `output:form_core` in starting_stock
2. [Execute] `shape_joint` to produce shaped joint output (required for assemble_unit)
3. [Execute] `assemble_unit` after verifying shaped joint and formed core prerequisites
4. [Execute] `calibrate_bench` to prepare fixture (independent of prior steps)
5. [Execute] `tune_unit` after confirming assemble_unit output
6. [Execute] `package_unit` after confirming tune_unit output
7. [Submit] Use `deliver` tool when all required outputs are available in available_outputs

## Cautions
- Avoid redundant processing of already-supplied core outputs (treat_core, form_core)
- Ensure work unit conservation across sequential operations (24 units available)
- Confirm delivery submission only when all product acceptance rules are satisfied (all outputs from step 6 must be present)
- Repeating any operation will scrap the workpiece and end the order

Current observations and environment feedback always override this skill.