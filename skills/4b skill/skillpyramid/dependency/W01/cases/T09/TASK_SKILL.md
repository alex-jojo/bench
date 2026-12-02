# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver one qualified product by sequentially executing core processing, joint activation, assembly, calibration, tuning, packaging, and final delivery.

## Possible Strategies
Follow the sequence: treat_core → form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. Ensure all prerequisite outputs are available before proceeding.

## Retrieved Lessons
- **product-creation-workflow**: Core processing (treat_core → form_core) and joint activation (activate_joint → shape_joint) are critical for product qualification.
- **dependency-w01-r08**: Delivery requires all intermediate outputs (activate_joint, form_core, etc.) and final packaging (package_unit).

## Execution Checklist
1. **treat_core**: Run core-treatment station to produce treated core (output:treat_core).  
2. **form_core**: Run core-forming station to produce formed core (output:form_core).  
3. **activate_joint**: Run joint-activation station to produce activated joint (output:activate_joint).  
4. **shape_joint**: Run joint-shaping station to produce shaped joint (output:shape_joint).  
5. **assemble_unit**: Run assembly station to combine components into unit (output:assemble_unit).  
6. **calibrate_bench**: Run fixture calibration to prepare for final steps (output:calibrate_bench).  
7. **tune_unit**: Run tuning station to finalize product (output:tune_unit).  
8. **package_unit**: Run packaging station to prepare for delivery (output:package_unit).  
9. **deliver**: Submit product for delivery acceptance using the deliver tool.

**State Checks**:  
- Confirm all required outputs (output:package_unit and intermediate steps) are present in available_outputs.  
- Ensure sufficient work_units (start with 24) and remaining_calls (start with 32).  

## Cautions
- Missing any prerequisite output (e.g., treat_core before form_core) results in workflow failure.  
- Repeating completed operations scraps the workpiece.  
- Use `inspect` to verify outputs before proceeding.  
- Final delivery requires all outputs in the acceptance rule.