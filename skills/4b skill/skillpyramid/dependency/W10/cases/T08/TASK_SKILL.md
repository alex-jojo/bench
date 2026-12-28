# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized workflow for manufacturing a qualified product through sequential processing stages, ensuring all required outputs are generated in a validated order to meet delivery acceptance criteria.

## Possible Strategies
1. **Core Processing**: Execute `form_core` and `treat_core` to generate formed and treated core outputs.
2. **Joint Processing**: Run `shape_joint` to produce shaped joint output (activated joint is already present).
3. **Assembly**: Use `assemble_unit` to combine core and joint into a unit.
4. **Calibration**: Run `calibrate_bench` to ensure fixture readiness.
5. **Tuning**: Execute `tune_unit` to finalize adjustments.
6. **Packaging**: Use `package_unit` to prepare for delivery.
7. **Delivery**: Submit via `deliver` only when all acceptance rule outputs are validated.

## Retrieved Lessons
- **product-production-workflow-framework**: Ensures sequential tool dependency management for core and joint processing.
- **dependency-w10-r09**: Confirms core-joint processing sequence (form_core → shape_joint → assemble_unit) is critical.
- **dependency-w10-r05**: Validates that `form_core` and `assemble_unit` are essential for product acceptance.

## Execution Checklist
1. **Check starting stock**: Confirm `output:activate_joint` is available.  
2. **Run `form_core`**: Generate `output:form_core` (requires `treat_core` to be completed).  
3. **Run `treat_core`**: Generate `output:treat_core` (prerequisite for `form_core`).  
4. **Run `shape_joint`**: Generate `output:shape_joint` (required for assembly).  
5. **Run `assemble_unit`**: Combine core and joint into a unit (requires `form_core` and `shape_joint`).  
6. **Run `calibrate_bench`**: Ensure fixture calibration (required for tuning).  
7. **Run `tune_unit`**: Finalize adjustments (requires calibration).  
8. **Run `package_unit`**: Prepare product for delivery (requires assembled unit).  
9. **Run `deliver`**: Submit product for acceptance when all outputs are validated.

## Cautions
- Missing prerequisites (e.g., untreated core, unshaped joint) prevent downstream steps.  
- Repeating completed operations or using missing inputs invalidates the workpiece.  
- Work units and tool availability must support all required processing.  
- Calibration and tuning are critical for final product quality.  
- Always verify `available_outputs` before submission.  
- Adjust sequence if alternative paths (e.g., calibrating before forming) are validated by environment feedback.  

Current observations and environment feedback always override this skill.