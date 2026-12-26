# Product Assembly and Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using pre-existing core components (treated_core, formed_core) and complete required processing steps to meet delivery criteria.

## Possible Strategies
Follow the structured sequence: joint shaping → calibration → assembly → tuning → packaging → delivery, leveraging pre-existing core outputs.

## Retrieved Lessons
- **product-assembly-pattern**: Sequential core, joint, and calibration processing.
- **structured-sequential-product-assembly**: Step-ordering for core, joint, calibration, assembly, tuning, and packaging.
- **dependency-w09-r08**: Resource management and validation of required outputs.

## Execution Checklist
1. **Activate Joint**: Run `activate_joint` to produce activated_joint (requires treated_core).  
2. **Shape Joint**: Run `shape_joint` to produce shaped_joint (requires activated_joint).  
3. **Calibrate Bench**: Run `calibrate_bench` to produce calibrated_fixture (requires shaped_joint).  
4. **Assemble Unit**: Run `assemble_unit` to produce assembled_unit (requires treated_core, shaped_joint).  
5. **Tune Unit**: Run `tune_unit` to produce tuned_unit (requires assembled_unit).  
6. **Package Unit**: Run `package_unit` to produce packaged_unit (requires tuned_unit).  
7. **Deliver**: Submit via `deliver` when all outputs are validated.  

**State Checks**:  
- Ensure `treated_core` and `formed_core` are available (pre-existing).  
- Verify outputs from previous steps are present in `available_outputs`.  
- Confirm sufficient work units (≥1 per processing step).  

## Cautions
- Missing any prerequisite output (e.g., `activated_joint` for `shape_joint`) invalidates the workpiece.  
- Reorder independent steps (e.g., `calibrate_bench` after assembly) only if dependencies are met.  
- Final `deliver` requires all acceptance criteria (e.g., `package_unit`) to be present.  
- Avoid redundant operations that would scrap the workpiece.  

Current observations and environment feedback always override this skill.