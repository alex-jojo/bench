# Product Delivery Qualification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product by completing remaining processing steps and ensuring all delivery acceptance rules are satisfied.

## Possible Strategies
Leverage pre-existing core and joint outputs to minimize processing steps. Execute missing assembly operations if required, package the completed unit, and submit for delivery acceptance.

## Retrieved Lessons
- **form-core-output**: Core formation is already complete and available for reuse.
- **dependency-w06-r10**: Assembly and core processing sequences are critical for qualification; all seven intermediate outputs are required for delivery.
- **dependency-w06-r20**: Delivery requires all processed outputs to be present, including package_unit which was previously missing in a failed attempt.

## Execution Checklist
1. **Inspect available_outputs** to confirm presence of required pre-existing outputs (treated core, formed core, activated joint, assembly-station output, shaped joint).
2. **Execute missing operations** in any order:
   - Run `calibrate_bench` to produce `output:calibrate_bench` if not already present.
   - Run `tune_unit` to produce `output:tune_unit` if not already present.
   - Run `package_unit` to produce `output:package_unit` if not already present.
3. **Verify all required outputs** are present via inspection (treated core, formed core, activated joint, assembly-station output, shaped joint, calibrate_bench, tune_unit, package_unit).
4. **Submit via `deliver`** when all outputs are confirmed.

## Cautions
- Avoid reprocessing already-completed steps (e.g., re-running `form_core` or `assemble_unit`) which would waste work units and calls.
- Ensure `package_unit` is executed before delivery, as its absence caused a previous delivery failure.
- Confirm all seven intermediate outputs are present before submission, as delivery acceptance rules are strict and untested sequences may fail.

Current observations and environment feedback always override this skill.