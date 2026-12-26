# Product Delivery with Pre-Prepared Core Outputs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product by completing required assembly, tuning, and packaging steps when treated and formed core outputs are already present in starting stock.

## Possible Strategies
Leverage pre-existing core outputs to complete the assembly sequence (shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit) and submit via deliver tool, minimizing redundant processing.

## Retrieved Lessons
- **form-core-output**: Core formation is already complete and available in starting stock
- **dependency-w06-r20**: Delivery requires all qualified product outputs (including shaped joint, calibrated fixture, assembly, tuning, and packaging)
- **dependency-w06-r10**: Core processing must be followed by sequential assembly operations to meet delivery requirements

## Execution Checklist
1. [Inspect] Verify available_outputs to confirm presence of `output:treat_core` and `output:form_core` from starting stock
2. [Execute] Run `shape_joint` at joint-shaping station to produce shaped joint output
3. [Execute] Run `calibrate_bench` for fixture calibration output
4. [Execute] Run `assemble_unit` at assembly station
5. [Execute] Run `tune_unit` at tuning station
6. [Execute] Run `package_unit` at packaging station
7. [Inspect] Confirm all required outputs (shape_joint, calibrate_bench, assemble_unit, tune_unit, package_unit) are present in available_outputs
8. [Submit] Use `deliver` tool to submit completed product

## Cautions
- Never repeat completed operations (e.g., re-running `treat_core` or `form_core` would scrap the workpiece)
- Verify work unit consumption (5 units required for missing steps, 24 available)
- Ensure all delivery prerequisites are met before submission
- If any step fails, inspect episode_completed_operations to diagnose missing prerequisites

Current observations and environment feedback always override this skill.