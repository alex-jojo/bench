# Tune Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (output:tune_unit) by executing the tuning station process when required inputs are available.

## Possible Strategies
Execute the tuning station process directly, as the required inputs (treated core and formed core) are already present in the starting stock. No additional calibration or assembly steps are needed, as the starting stock satisfies all prerequisites.

## Retrieved Lessons
- **dependency-w09-r08**: Confirm input availability checks for the tuning station. The treated core and formed core are pre-supplied, so the tuning station can be executed directly.
- **product-assembly-pattern**: Follow the sequential processing logic, but skip steps that are already completed (e.g., core processing, joint shaping, calibration) since their outputs are pre-supplied.

## Execution Checklist
1. **Run the tuning station** to produce the tuning-station output (`tune_unit`). This requires the treated core and formed core outputs, which are already present in the starting stock.
2. **Submit the produced output** using the `finish_work_order` tool, as the workpiece meets the target requirements.

## Cautions
- Ensure the treated core and formed core outputs are present in the starting stock before executing the tuning station.
- Verify that sufficient work units (at least 1) are available for the tuning station process.
- No additional calibration or assembly steps are required, as their outputs are already pre-supplied.
- If the tuning station fails, check for unobserved dependencies (e.g., calibration steps) that may be required, though this is unlikely given the starting stock conditions.

Current observations and environment feedback always override this skill.