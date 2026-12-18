# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product by sequentially executing joint activation, joint shaping, unit assembly, calibration, tuning, packaging, and final delivery steps, leveraging pre-existing treated_core and formed_core outputs from starting_stock.

## Possible Strategies
1. **Leverage Pre-Existing Cores**: Use the already available `form_core` (from starting_stock) and `treat_core` (from starting_stock) as inputs.
2. **Sequential Processing**: Execute `activate_joint` and `shape_joint` to generate required joint outputs for assembly.
3. **Assembly and Calibration**: Assemble the unit using `assemble_unit`, then calibrate the bench with `calibrate_bench`.
4. **Finalize and Package**: Run `tune_unit` to finalize functionality and `package_unit` to prepare for delivery.
5. **Submission**: Use `deliver` to submit the completed product once all required outputs are available.

## Retrieved Lessons
- **product-delivery-workflow**: Requires sequential execution of core formation, assembly, calibration, tuning, packaging, and delivery steps.
- **dependency-w07-r02**: Direct use of treated stock for core formation if already present.
- **dependency-w07-r07**: Assembly sequence for product Nova using pre-qualified joints and cores.
- **dependency-w07-r08**: Sequential processing framework for product delivery with explicit dependency order.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `form_core` and `treat_core` are available (already present).  
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.  
3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.  
4. **Assemble Unit**: Use `assemble_unit` with `form_core` and shaped joint outputs.  
5. **Calibrate Bench**: Run `calibrate_bench` to ensure precision.  
6. **Tune Unit**: Execute `tune_unit` to finalize functionality.  
7. **Package Unit**: Run `package_unit` to prepare the product for delivery.  
8. **Deliver**: Submit the product via `deliver` once all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available.  

## Cautions
- **Avoid Redundant Steps**: Skip `form_core` and `treat_core` as they are already present in starting_stock.  
- **Resource Monitoring**: Ensure sufficient work_units (24 available) for all steps.  
- **Prerequisite Checks**: Confirm each output is available before proceeding to the next step.  
- **Submission Validity**: Only invoke `deliver` when all required outputs are in `available_outputs`.  

Current observations and environment feedback always override this skill.