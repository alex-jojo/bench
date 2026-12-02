# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by sequentially executing core formation, joint shaping, assembly, calibration, tuning, packaging, and delivery, leveraging the pre-supplied treated core and activated joint.

## Possible Strategies
1. **Form Core**: Use the pre-supplied treated core to generate the formed core output.  
2. **Shape Joint**: Process the formed core to create the shaped joint output.  
3. **Assemble Unit**: Combine the shaped joint, activated joint (from starting stock), and formed core to produce the assembled unit.  
4. **Calibrate Bench**: Ensure calibration fixtures are ready for subsequent steps.  
5. **Tune Unit**: Adjust the assembled unit to meet qualification standards.  
6. **Package Unit**: Package the tuned unit for delivery.  
7. **Deliver**: Submit the packaged product for final acceptance.  

## Retrieved Lessons
- **dependency-w05-r09**: The sequence of `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, and `deliver` is validated.  
- **dependency-w05-r05**: The `assemble_unit` requires `form_core`, `shape_joint`, and `activate_joint` (pre-supplied).  
- **dependency-w05-r11**: The `form_core` step is enabled by the pre-supplied `treat_core` from starting stock.  

## Execution Checklist
- **Form Core**: Execute `form_core` to generate `output:form_core` (requires `output:treat_core` from starting stock).  
- **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint` (requires `output:form_core`).  
- **Assemble Unit**: Execute `assemble_unit` to generate `output:assemble_unit` (requires `output:form_core`, `output:shape_joint`, and `output:activate_joint` from starting stock).  
- **Calibrate Bench**: Execute `calibrate_bench` to generate `output:calibrate_bench` (optional but required for assembly compatibility).  
- **Tune Unit**: Execute `tune_unit` to generate `output:tune_unit` (requires `output:assemble_unit`).  
- **Package Unit**: Execute `package_unit` to generate `output:package_unit` (requires `output:tune_unit`).  
- **Deliver**: Execute `deliver` to submit the packaged product for acceptance.  

## Cautions
- **Prerequisite Order**: Ensure steps are executed in sequence to avoid missing prerequisites (e.g., `form_core` must precede `shape_joint`).  
- **Work Units**: Monitor remaining work units (start with 24) to avoid overuse.  
- **Error Handling**: If `form_core` fails (e.g., due to missing inputs), the work order is invalidated.  
- **Submission**: Use `deliver` only when all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.  

Current observations and environment feedback always override this skill.