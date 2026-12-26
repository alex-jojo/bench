# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product by validating pre-stocked components, executing missing assembly steps, and submitting via deliver tool when all requirements are met

## Possible Strategies
1. Validate starting_stock components using inspect
2. Execute required assembly steps (package_unit, tune_unit) if missing
3. Verify product completeness through inspection
4. Submit via deliver tool when all requirements are met

## Retrieved Lessons
- **dependency-w11-r20**: Direct submission is only valid when target output is explicitly present in starting_stock. For delivery, all required outputs must be confirmed through inspection.
- **validate-processing-prerequisites**: Prerequisite validation must occur before any processing step to avoid irreversible failures.
- **dependency-w11-r18**: Product acceptance requires all outputs in the acceptance rule to be explicitly completed. Missing steps like package_unit or tune_unit may prevent delivery.

## Execution Checklist
1. Use `inspect` to confirm available_outputs contains:
   - treated_core (from starting_stock)
   - formed_core (from starting_stock)
   - shaped_joint (from starting_stock)
   - activated_joint (from starting_stock)
2. Validate prerequisites for package_unit and tune_unit using `validate-processing-prerequisites`
3. If package_unit is missing:
   - Execute `package_unit` to produce output:package_unit
4. If tune_unit is missing:
   - Execute `tune_unit` to produce output:tune_unit
5. Reinspect to confirm all required outputs are present in available_outputs
6. Use `deliver` to submit the product for delivery acceptance

## Cautions
- Avoid reprocessing outputs already present in starting_stock (e.g., form_core, treat_core)
- Ensure all assembly steps (package_unit, tune_unit) are completed before delivery
- Respect single-use processing constraints: repeating operations will scrap the workpiece
- Verify through inspection that all required outputs are present before submission

Current observations and environment feedback always override this skill.