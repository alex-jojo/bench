# Product Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of processing steps required to produce qualified products, ensuring all intermediate outputs are generated in defined order.

## Possible Strategies
Leverage pre-existing treated and formed core outputs to sequentially execute joint activation, shaping, assembly, calibration, tuning, and packaging steps to meet delivery requirements.

## Retrieved Lessons
- **product-assembly-workflow**: Sequential processing order (treat_core → form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit)
- **dependency-w01-r09**: Core treatment/forming precedence and requirement for all outputs in acceptance rule
- **dependency-w01-r05**: Starting stock constraints and submission via finish_work_order when assemble_unit is complete

## Execution Checklist
1. **Activate Joint**: Run `activate_joint` using pre-supplied `form_core` (requires `form_core` from starting_stock)
2. **Shape Joint**: Run `shape_joint` using output from `activate_joint`
3. **Assemble Unit**: Run `assemble_unit` using `form_core` and `shape_joint` outputs
4. **Calibrate Bench**: Run `calibrate_bench` (no prerequisites beyond starting_stock)
5. **Tune Unit**: Run `tune_unit` using assembled unit from `assemble_unit`
6. **Package Unit**: Run `package_unit` using tuned unit from `tune_unit`
7. **Submit for Delivery**: Use `deliver` tool when all required outputs (`assemble_unit`, `package_unit`, `tune_unit`, `calibrate_bench`, `shape_joint`) are present

## Cautions
- Avoid repeating completed operations (processing is single-use)
- Ensure prerequisite outputs are available before proceeding (e.g., `form_core` must be present for `activate_joint`)
- Monitor work unit consumption (each processing step costs 1 work unit)
- Verify all required outputs are present in `available_outputs` before submission
- Do not skip `package_unit` as it is explicitly required for delivery acceptance

Current observations and environment feedback always override this skill.