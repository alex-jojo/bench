# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing a sequence of processing steps, ensuring all prerequisites are met and outputs are validated.

## Possible Strategies
1. Execute core formation, joint shaping, calibration, assembly, tuning, and packaging in sequence.
2. Validate each output with inspection before proceeding to the next step.
3. Submit the final product for delivery once all required outputs are available.

## Retrieved Lessons
- **dependency-w11-r08**: Sequential processing is critical for delivery acceptance. Steps must follow: shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. However, prerequisites for assemble_unit (form_core, treat_core) and calibrate_bench (activate_joint) must be addressed first.
- **dependency-w11-r13**: Assemble_unit requires form_core, treat_core, shape_joint, and calibrate_bench. These must be completed before assembly.
- **dependency-w11-r20**: Avoid redundant processing on pre-existing outputs. Since starting_stock is empty, all steps are required.
- **dependency-w11-r06**: Calibrate_bench requires activate_joint and shape_joint. Activate_joint must be processed before calibration.

## Execution Checklist
1. **Form Core**:  
   - Call `form_core` to produce `output:form_core`.  
   - Inspect to confirm `form_core` is available.  

2. **Treat Core**:  
   - Call `treat_core` to produce `output:treat_core`.  
   - Inspect to confirm `treat_core` is available.  

3. **Shape Joint**:  
   - Call `shape_joint` to produce `output:shape_joint`.  
   - Inspect to confirm `shape_joint` is available.  

4. **Activate Joint**:  
   - Call `activate_joint` to produce `output:activate_joint`.  
   - Inspect to confirm `activate_joint` is available.  

5. **Calibrate Bench**:  
   - Call `calibrate_bench` to produce `output:calibrate_bench`.  
   - Inspect to confirm `calibrate_bench` is available.  

6. **Assemble Unit**:  
   - Call `assemble_unit` to produce `output:assemble_unit`.  
   - Inspect to confirm `assemble_unit` is available.  

7. **Tune Unit**:  
   - Call `tune_unit` to produce `output:tune_unit`.  
   - Inspect to confirm `tune_unit` is available.  

8. **Package Unit**:  
   - Call `package_unit` to produce `output:package_unit`.  
   - Inspect to confirm `package_unit` is available.  

9. **Deliver**:  
   - Call `deliver` to submit the product for delivery.  
   - Inspect to confirm delivery acceptance.  

## Cautions
- **Prerequisite Checks**: Ensure all required outputs (e.g., `form_core`, `treat_core`, `shape_joint`, `activate_joint`, `calibrate_bench`) are available before proceeding to the next step.  
- **Avoid Redundancy**: Do not reprocess steps if outputs are already validated.  
- **Resource Limits**: Monitor remaining work units (24 available) and calls (32 remaining). Each processing step consumes 1 work unit and 1 call.  
- **Submission Tool**: Use `deliver` as the submission tool, which requires all intermediate outputs and the pre-existing `treat_core`, `form_core`, and `activate_joint` from starting stock.  

Current observations and environment feedback always override this skill.