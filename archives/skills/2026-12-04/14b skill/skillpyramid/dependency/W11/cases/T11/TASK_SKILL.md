# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-delivery workflow to produce and deliver a qualified product when treated core and formed core outputs are pre-stocked in the workpiece

## Possible Strategies
1. Validate starting_stock contains required base outputs (treated_core, form_core)
2. Execute missing processing steps in dependency order (assemble_unit → tune_unit → package_unit)
3. Confirm all delivery requirements are met through inspection
4. Submit via deliver tool when all requirements are satisfied

## Retrieved Lessons
- **dependency-w11-r20**: Direct submission is only valid when target output is explicitly present in starting_stock and no processing steps are required
- **validate-processing-prerequisites**: All processing steps must be validated for required inputs before execution to avoid redundant operations
- **dependency-w11-r18**: Product-orion acceptance requires all outputs in its acceptance rule (including package_unit and tune_unit) to be explicitly completed
- **dependency-w11-r01**: Treated core in starting_stock must be validated as a prerequisite before executing dependent steps

## Execution Checklist
1. [Inspect] Read available_outputs and remaining resources to confirm starting_stock contains:
   - output:treat_core
   - output:form_core
2. [Validate] Use validate-processing-prerequisites to confirm no redundant operations are needed for existing outputs
3. [Assemble] Execute assemble_unit (requires output:form_core) to produce output:assemble_unit
4. [Tune] Execute tune_unit (requires output:assemble_unit) to produce output:tune_unit
5. [Package] Execute package_unit (requires output:tune_unit) to produce output:package_unit
6. [Inspect] Reinspect to confirm all required outputs are available:
   - output:treat_core (from starting_stock)
   - output:form_core (from starting_stock)
   - output:assemble_unit
   - output:tune_unit
   - output:package_unit
7. [Deliver] Submit via deliver tool when all product acceptance requirements are satisfied

## Cautions
- Avoid reprocessing outputs already present in starting_stock (e.g., form_core, treat_core) to prevent workpiece scrapping
- Ensure work_units are sufficient for required operations (24 available units)
- Confirm deliver tool is used only when all product acceptance requirements are explicitly satisfied
- Do not assume dependencies between unrelated steps (e.g., calibrate_bench is not required unless explicitly needed)

Current observations and environment feedback always override this skill.