# Assemble and Package Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product using pre-existing treated core, formed core, and activated joint components, then package and deliver it to meet delivery requirements.

## Possible Strategies
1. **Calibrate Bench**: Ensure fixtures are properly calibrated before assembly.
2. **Assemble Unit**: Combine core and joint components into a finished unit.
3. **Tune Unit**: Adjust the assembled unit to meet quality standards.
4. **Package Unit**: Prepare the finished unit for delivery.
5. **Deliver**: Submit the packaged product for acceptance.

## Retrieved Lessons
- **product-processing-workflow**: Requires sequential steps including calibration, assembly, and packaging.
- **sequential-core-processing-workflow**: Emphasizes interdependent steps for core and joint processing.
- **dependency-w09-r10**: Confirms that delivery requires calibration, assembly, tuning, and packaging.

## Execution Checklist
- **Calibrate Bench**: Run `calibrate_bench` to ensure proper fixture alignment (required for assembly).
- **Assemble Unit**: Use `assemble_unit` to combine pre-existing core and joint components.
- **Tune Unit**: Execute `tune_unit` to adjust the assembled unit to specifications.
- **Package Unit**: Apply `package_unit` to prepare the finished product for delivery.
- **Deliver**: Submit the packaged product using `deliver` when all outputs are met.

## Cautions
- Ensure all prerequisites (e.g., calibrated bench, assembled unit) are completed before proceeding.
- Avoid redundant processing of already completed steps (e.g., `form_core` and `treat_core` are pre-supplied).
- Monitor work units and remaining calls to avoid exceeding limits.
- If `package_unit` fails due to missing prerequisites, re-evaluate the sequence of steps.

Current observations and environment feedback always override this skill.