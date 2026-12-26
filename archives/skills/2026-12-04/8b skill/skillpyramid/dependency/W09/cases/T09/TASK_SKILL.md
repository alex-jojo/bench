# Product Delivery Workflow with Core Treatment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core treatment, joint shaping, unit assembly, calibration, tuning, packaging, and final submission.

## Possible Strategies
1. Execute core treatment (`treat_core`) as the foundational step to enable core formation.
2. Form the core (`form_core`) using the treated core output.
3. Shape the joint (`shape_joint`) and activate it using the starting stock's `activated_joint`.
4. Assemble the unit (`assemble_unit`) with the formed core and shaped joint.
5. Calibrate the bench (`calibrate_bench`) to prepare for tuning.
6. Tune the assembled unit (`tune_unit`) using the calibrated bench.
7. Package the completed unit (`package_unit`) for delivery.
8. Validate all outputs via inspection (`inspect`) before final submission.
9. Submit the product for delivery using the `deliver` tool.

## Retrieved Lessons
- **treat-core-operation**: Core treatment is a prerequisite for core formation and must be executed first.
- **dependency-w09-r08**: Delivery requires sequential processing of core treatment, joint shaping, assembly, calibration, tuning, and packaging.
- **dependency-w09-r03**: Direct output activation (e.g., `treat_core`) is valid for local targets, but this workflow uses sequential processing for product delivery.

## Execution Checklist
1. **Run `treat_core`** to produce the treated core (prerequisite for `form_core`).  
   - Input: Starting stock (no prior operations).  
   - Output: `output:treat_core`.  
   - Cost: 1 work unit.  

2. **Run `form_core`** using the treated core.  
   - Input: `output:treat_core`.  
   - Output: `output:form_core`.  
   - Cost: 1 work unit.  

3. **Run `shape_joint`** to generate the shaped joint.  
   - Input: Starting stock `activated_joint`.  
   - Output: `output:shape_joint`.  
   - Cost: 1 work unit.  

4. **Run `assemble_unit`** with the formed core and shaped joint.  
   - Input: `output:form_core` and `output:shape_joint`.  
   - Output: `output:assemble_unit`.  
   - Cost: 1 work unit.  

5. **Run `calibrate_bench`** to prepare the fixture.  
   - Input: No prerequisites (starting stock).  
   - Output: `output:calibrate_bench`.  
   - Cost: 1 work unit.  

6. **Run `tune_unit`** using the assembled unit and calibrated bench.  
   - Input: `output:assemble_unit` and `output:calibrate_bench`.  
   - Output: `output:tune_unit`.  
   - Cost: 1 work unit.  

7. **Run `package_unit`** with all prior outputs.  
   - Input: `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`.  
   - Output: `output:package_unit`.  
   - Cost: 1 work unit.  

8. **Inspect** available outputs and remaining resources to confirm all prerequisites are met.  
   - Verify `output:treat_core`, `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit` are available.  

9. **Submit for delivery** using the `deliver` tool.  
   - Input: All required outputs from prior steps.  
   - Output: `delivered` (target completion).  
   - Cost: 0 work units.  

## Cautions
- **Prerequisite dependency**: `treat_core` must complete before `form_core`; skipping it will fail `form_core`.  
- **Single-use constraint**: Repeating any operation after success scraps the workpiece.  
- **Resource limits**: 7 work units are consumed in this workflow (24 available, so no risk of failure due to resource exhaustion).  
- **Order sensitivity**: Calibrate the bench (`calibrate_bench`) before tuning (`tune_unit`); reversing this step will fail `tune_unit`.  
- **Inspection requirement**: Always verify outputs via `inspect` before proceeding to the next step to avoid missing prerequisites.