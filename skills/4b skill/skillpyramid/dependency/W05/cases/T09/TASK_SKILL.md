# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for assembling complex products via sequential processing of core and joint operations, followed by calibration, tuning, and packaging to meet product acceptance criteria.

## Possible Strategies
Follow hierarchical core/joint processing flow (form_core -> treat_core -> shape_joint -> activate_joint -> assemble_unit) followed by calibration, tuning, and packaging to meet delivery requirements.

## Retrieved Lessons
- hierarchical-sequential-core-joint-assembly (core/joint processing order)
- sequential-product-assembly (final packaging requirements)
- dependency-w05-r04 (starting stock constraints)

## Execution Checklist
1. **Core Preparation**: Execute `treat_core` to process raw materials into treated core.  
2. **Core Formation**: Apply `form_core` to shape the treated core into a formed core.  
3. **Joint Shaping**: Use `shape_joint` to create the required shaped joint from activated joint.  
4. **Joint Activation**: Run `activate_joint` to produce the activated joint output.  
5. **Assembly**: Run `assemble_unit` to combine core and joint components.  
6. **Calibration**: Perform `calibrate_bench` to ensure dimensional accuracy.  
7. **Tuning**: Execute `tune_unit` to finalize product performance characteristics.  
8. **Packaging**: Complete `package_unit` to prepare the product for delivery.  
9. **Delivery**: Submit the final product via `deliver` tool when all outputs are validated.  

## Cautions
- Must maintain processing order to avoid scrapping; skipping or reordering steps invalidates the workpiece.  
- Monitor work_units closely; each operation consumes one work unit.  
- Ensure all acceptance rule outputs are generated before delivery.  
- If `inspect` reveals missing outputs, retrace steps to identify and resolve prerequisites.  
- The `deliver` tool can only be used when all required outputs (`form_core`, `treat_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs`.  

Current observations and environment feedback always override this skill.