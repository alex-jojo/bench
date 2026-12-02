# Product-Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by executing core treatment, joint shaping, and bench calibration steps in the correct sequence.

## Possible Strategies
1. Execute core treatment to produce `output:treat_core` (prerequisite for shaping and calibration)
2. Shape the joint using `shape_joint` after verifying core treatment completion
3. Calibrate the bench using `calibrate_bench` after verifying joint shaping
4. Submit the completed product via `finish_work_order` once all required outputs are available

## Retrieved Lessons
- **Core Treatment First**: `treat_core` must precede `shape_joint` and `calibrate_bench` (dependency-w09-r06)
- **Inspection Verification**: Each step requires inspection to confirm output availability (dependency-w09-r03)
- **Direct Submission**: Use `finish_work_order` for product acceptance, not `deliver` (dependency-w09-r06)

## Execution Checklist
1. **Execute `treat_core`** to produce treated core (1 work unit)
2. **Inspect** available_outputs to confirm `output:treat_core` (0 work units)
3. **Execute `shape_joint`** to produce shaped joint (1 work unit)
4. **Inspect** available_outputs to confirm `output:shape_joint` (0 work units)
5. **Execute `calibrate_bench`** to produce calibrated fixture (1 work unit)
6. **Inspect** available_outputs to confirm `output:calibrate_bench` (0 work units)
7. **Submit via `finish_work_order`** when all required outputs are available (0 work units)

## Cautions
- Do not skip inspection steps - missing prerequisites will scrap the workpiece
- Ensure all three required outputs (`treat_core`, `shape_joint`, `calibrate_bench`) are available before submission
- This workflow assumes starting_stock contains `activated_joint` from initial stock
- Requires 3 work units and 7 calls for full execution

Current observations and environment feedback always override this skill.