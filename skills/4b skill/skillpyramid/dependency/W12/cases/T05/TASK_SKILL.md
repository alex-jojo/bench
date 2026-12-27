# Assemble and Deliver Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a product delivery workflow using pre-supplied core and joint components to assemble, tune, and package a qualified product.

## Possible Strategies
Use pre-supplied treated core, formed core, shaped joint, and activated joint to assemble, calibrate, tune, and package the product for delivery via sequential tool use.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Execute steps in order, reusing pre-supplied outputs.
- **dependency-w12-r08**: Pre-supplied components (treated core, formed core, shaped joint, activated joint) eliminate redundant processing.
- **dependency-w12-r05**: Qualified product requires assembled unit, calibration, tuning, and packaging.

## Execution Checklist
1. **Assemble Core-Joint Unit**: Run `assemble_unit` to combine formed core and shaped joint (pre-supplied).
2. **Calibrate Bench**: Run `calibrate_bench` to prepare the assembled unit for tuning.
3. **Tune Unit**: Run `tune_unit` to finalize the assembled unit.
4. **Package Unit**: Run `package_unit` to prepare the product for delivery.
5. **Submit for Delivery**: Use `deliver` when all required outputs are present.

## Cautions
- Avoid redundant processing of pre-supplied outputs (e.g., no need to re-run `form_core` or `treat_core`).
- Ensure sufficient work units (24 available) for sequential steps.
- Verify all acceptance rules are met before submission to avoid irreversible failures.
- Current observations and environment feedback always override this skill.