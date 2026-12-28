# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A sequential manufacturing workflow to produce and deliver a qualified product by completing core formation, joint shaping, assembly, calibration, tuning, packaging, and final delivery.

## Possible Strategies
Follow the canonical product manufacturing workflow, ensuring all prerequisite outputs are generated in order before final delivery. Execute each processing step only after its required inputs are available, and trigger delivery once all acceptance criteria are met.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Sequential processing order for core treatment, formation, joint shaping, assembly, calibration, tuning, packaging, and delivery.
- **dependency-w08-r09**: Qualification requires completing form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, and package_unit, leveraging pre-supplied activated_joint and treated_core.
- **dependency-w08-r01**: treat_core is pre-supplied, eliminating the need for reprocessing.

## Execution Checklist
1. **Form Core**  
   - Execute `form_core` after `treat_core` (pre-supplied) is available.  
   - Ensure `output:form_core` is generated.  

2. **Shape Joint**  
   - Run `shape_joint` after `activate_joint` (pre-supplied) is available.  
   - Confirm `output:shape_joint` is produced.  

3. **Assemble Unit**  
   - Complete `assemble_unit` after `form_core` and `shape_joint` are processed.  
   - Verify `output:assemble_unit` is present.  

4. **Calibrate Bench**  
   - Execute `calibrate_bench` following assembly.  
   - Ensure `output:calibrate_bench` is generated.  

5. **Tune Unit**  
   - Run `tune_unit` after calibration and assembly.  
   - Confirm `output:tune_unit` is produced.  

6. **Package Unit**  
   - Use `package_unit` to finalize the product.  
   - Verify `output:package_unit` is available.  

7. **Deliver**  
   - Submit via `deliver` when all outputs meet acceptance rules.  
   - Ensure `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit` are present.  

## Cautions
- Missing any prerequisite output invalidates subsequent steps.  
- Do not reprocess already completed outputs (e.g., `treat_core`).  
- Ensure all calibration and tuning steps are completed before packaging and delivery.  
- If `package_unit` fails, verify acceptance rules include all required outputs.  
- Use `inspect` to confirm available outputs and completed operations before delivery.