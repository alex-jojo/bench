# Product Delivery with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly-and-delivery task requiring validation of prerequisites before executing core operations and delivering the final product.

## Possible Strategies
1. Inspect current available outputs to identify missing required processing steps
2. Execute missing processing steps in the correct sequence while validating prerequisites for each operation
3. Confirm all required outputs are present and valid through inspection
4. Submit the product for delivery acceptance using the deliver tool

## Retrieved Lessons
- **dependency-w05-r08** confirms that completing `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` in sequence followed by `deliver` satisfies delivery acceptance conditions
- **core-formation-prerequisite-validation** emphasizes the necessity of validating prerequisites before executing any core operation to prevent irreversible failures
- **dependency-w05-r19** shows that treat_core, form_core, shape_joint, and assemble_unit are required steps but insufficient for product acceptance without additional validation

## Execution Checklist
1. Use `inspect` to verify current available outputs and remaining resources
2. Validate prerequisites for each required operation using core-formation-prerequisite-validation
3. Execute missing processing steps in sequence:
   - `form_core` (if not already present in starting_stock)
   - `shape_joint`
   - `assemble_unit`
   - `calibrate_bench`
   - `tune_unit`
   - `package_unit`
4. Use `inspect` again to confirm all required outputs are present and valid
5. Submit the completed product using `deliver` tool only after all required outputs are confirmed

## Cautions
- Repeating completed operations will permanently scrap the workpiece and end the order
- Must ensure correct processing order to meet acceptance rules
- Work units are limited (24 available) - optimize processing to avoid resource exhaustion
- Always validate prerequisites before executing any core operation
- Use `inspect` to confirm output availability before submission

Current observations and environment feedback always override this skill.