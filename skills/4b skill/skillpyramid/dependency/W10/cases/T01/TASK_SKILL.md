# Product-Vela Production Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized workflow for manufacturing a qualified product-vela through sequential processing stages, ensuring all required outputs are generated in a validated order to meet delivery acceptance criteria.

## Possible Strategies
1. **Core Preparation**: Execute `form_core` to generate the formed core output.  
2. **Core Treatment**: Run `treat_core` to produce the treated core output.  
3. **Joint Shaping**: Use `shape_joint` to create the shaped joint output.  
4. **Joint Activation**: Activate the joint via `activate_joint` to produce the activated joint output.  
5. **Unit Assembly**: Assemble components using `assemble_unit` to generate the assembled unit output.  
6. **Fixture Calibration**: Calibrate the bench with `calibrate_bench` to ensure fixture readiness.  
7. **Tuning**: Finalize adjustments with `tune_unit` to produce the tuned unit output.  
8. **Packaging**: Package the unit using `package_unit` to prepare for delivery.  
9. **Delivery**: Submit via `finish_work_order` only when all acceptance rule outputs are validated.  

## Retrieved Lessons
- **product-production-workflow-framework**: Sequential dependency management for core and joint processing.  
- **dependency-w10-r06**: Qualified product-vela requires shaped joint, assembled unit, calibrated bench, and final submission.  
- **dependency-w10-r09**: Core formation → joint shaping → assembly → calibration → tuning → packaging → delivery is validated.  

## Execution Checklist
1. **Form Core**: Run `form_core` to generate `output:form_core`.  
   - Requires: No prerequisites (raw stock).  
   - Output: `output:form_core`.  
2. **Treat Core**: Execute `treat_core` to produce `output:treat_core`.  
   - Requires: `output:form_core` (from step 1).  
   - Output: `output:treat_core`.  
3. **Shape Joint**: Use `shape_joint` to create `output:shape_joint`.  
   - Requires: No prerequisites (raw stock).  
   - Output: `output:shape_joint`.  
4. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.  
   - Requires: `output:shape_joint` (from step 3).  
   - Output: `output:activate_joint`.  
5. **Assemble Unit**: Assemble components via `assemble_unit` to generate `output:assemble_unit`.  
   - Requires: `output:treat_core` (from step 2) and `output:activate_joint` (from step 4).  
   - Output: `output:assemble_unit`.  
6. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.  
   - Requires: No prerequisites (raw stock).  
   - Output: `output:calibrate_bench`.  
7. **Tune Unit**: Execute `tune_unit` to generate `output:tune_unit`.  
   - Requires: `output:assemble_unit` (from step 5) and `output:calibrate_bench` (from step 6).  
   - Output: `output:tune_unit`.  
8. **Package Unit**: Package the unit using `package_unit` to produce `output:package_unit`.  
   - Requires: `output:tune_unit` (from step 7).  
   - Output: `output:package_unit`.  
9. **Finish Work Order**: Submit via `finish_work_order` only when all outputs (`output:package_unit`, `output:tune_unit`, `output:assemble_unit`, `output:calibrate_bench`, etc.) are validated.  

## Cautions
- **Do not repeat completed operations**: Reusing already completed steps scraps the workpiece.  
- **Verify outputs before proceeding**: Use `inspect` to confirm availability of intermediate results.  
- **Resource constraints**: Ensure sufficient work units (24 available) for all steps.  
- **Order dependency**: Steps must follow the defined sequence; reordering invalidates dependencies.  
- **Submission validation**: `finish_work_order` is only valid when all acceptance rule outputs are present in `available_outputs`.  

Current observations and environment feedback always override this skill.