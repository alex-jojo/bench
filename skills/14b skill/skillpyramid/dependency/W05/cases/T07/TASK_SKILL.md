# Product-Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble, tune, and package a product-vela using pre-existing treated core, formed core, and activated joint outputs

## Possible Strategies
1. Validate starting_stock contains required pre-processed outputs (treated core, formed core, activated joint)
2. Execute assemble_unit to create assembly-station output
3. Execute tune_unit to create tuning-station output
4. Execute package_unit to create packaging-station output
5. Confirm all required outputs are available via inspect
6. Submit via finish_work_order when all prerequisites are met

## Retrieved Lessons
- From dependency-w05-r19: Assembly sequence requires validation of prerequisite outputs before execution
- From dependency-w05-r06: Product-vela requires explicit validation of form_core and calibrate_bench outputs (though calibrate_bench is not in starting_stock)
- From dependency-w05-r08: Final submission requires sequential execution of shape_joint, assemble_unit, calibrate_bench, tune_unit, and package_unit (but calibrate_bench is not required here)

## Execution Checklist
1. [Inspect] Confirm availability of treated core, formed core, and activated joint in starting_stock
2. [Assemble Unit] Execute assemble_unit to produce output:assemble_unit
3. [Tune Unit] Execute tune_unit to produce output:tune_unit
4. [Package Unit] Execute package_unit to produce output:package_unit
5. [Inspect] Verify all required outputs (assemble_unit, tune_unit, package_unit) are present in available_outputs
6. [Finish Work Order] Submit via finish_work_order when all required outputs are confirmed

## Cautions
- Do not reprocess already-present outputs (treated core, formed core, activated joint)
- Ensure work_units are sufficient for all required operations (minimum 3 units needed)
- Avoid repeating operations that would scrap the workpiece
- If calibrate_bench is unexpectedly required, validate prerequisites before execution
- Confirm product-vela acceptance rules include all generated outputs before submission

Current observations and environment feedback always override this skill.