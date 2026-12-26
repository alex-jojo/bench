# Form Core Direct Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-processing-output-generation for the formed core output when starting stock contains no prior processing outputs.

## Possible Strategies
1. Directly execute the core-forming station (`form_core`) since no prior operations are required based on starting_stock.
2. Validate output availability through inspection after processing.
3. Submit via `finish_work_order` only after confirming output:form_core is present.

## Retrieved Lessons
- **dependency-w09-r02** confirms that when `output:form_core` is missing from starting_stock, executing `form_core` is necessary to fulfill the target.
- **dependency-w09-r03** supports the direct-processing approach when the target output matches a single processing step's output.
- **sequential-prerequisite-fulfillment-for-product-assembly** provides validation patterns for ordered workflows, though no prerequisites are required here.

## Execution Checklist
1. Use `inspect` to confirm `available_outputs` is empty (no prior processing has been completed).
2. Execute `form_core` to generate the required `output:form_core` (costs 1 work unit).
3. Use `inspect` again to verify `output:form_core` is present in `available_outputs`.
4. Submit the work order using `finish_work_order` after validation.

## Cautions
- Do not assume prerequisites like `treat_core` are required unless explicitly stated in the current task's acceptance rules.
- Ensure at least 1 work unit is available before executing `form_core` (current resources: 24 work units).
- Always confirm `output:form_core` is present in `available_outputs` via inspection before submission to avoid failed orders.
- Repeating operations or skipping inspection may permanently scrap the workpiece.

Current observations and environment feedback always override this skill.