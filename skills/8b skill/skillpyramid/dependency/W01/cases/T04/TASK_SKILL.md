# Form Core with Calibration and Joint Shaping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` by sequentially executing calibration, joint shaping, and core forming steps, ensuring prerequisite outputs are available.

## Possible Strategies
1. **Calibrate the bench** to generate the calibrated fixture output (`output:calibrate_bench`).  
2. **Shape the joint** to produce the shaped joint output (`output:shape_joint`).  
3. **Form the core** using the calibrated fixture and shaped joint as prerequisites.  
4. **Submit** the completed workpiece via `finish_work_order` once `output:form_core` is generated.

## Retrieved Lessons
- **dependency-w01-r11**: `form_core` requires `calibrate_bench` and `shape_joint` as prerequisites.  
- **dependency-w01-r02**: Direct use of `form_core` is valid if `output:treat_core` is present, but this instance lacks it.  
- **dependency-w01-r09**: Sequential processing ensures prerequisite outputs are available for subsequent steps.  

## Execution Checklist
1. **Verify starting stock**: Confirm no prior processing has been performed (`starting_stock` is empty).  
2. **Run `calibrate_bench`**:  
   - Action: `calibrate_bench`  
   - Input: None (available in starting stock)  
   - Output: `output:calibrate_bench`  
3. **Run `shape_joint`**:  
   - Action: `shape_joint`  
   - Input: None (available in starting stock)  
   - Output: `output:shape_joint`  
4. **Run `form_core`**:  
   - Action: `form_core`  
   - Inputs: `output:calibrate_bench` (from Step 2) and `output:shape_joint` (from Step 3)  
   - Output: `output:form_core`  
5. **Inspect**:  
   - Action: `inspect`  
   - Verify `output:form_core` is in `available_outputs` and work units remain above zero.  
6. **Submit**:  
   - Action: `finish_work_order`  
   - Confirm submission via `finish_work_order` for the local target.  

## Cautions
- **Sequential dependency**: `calibrate_bench` and `shape_joint` must precede `form_core`.  
- **Resource constraints**: Ensure work units remain above zero (initial allocation: 24, cost: 3 units for core steps).  
- **No parallel processing**: Repeating steps or skipping prerequisites scraps the workpiece.  
- **Submission tool**: Use `finish_work_order` for local targets, not `deliver`.  

Current observations and environment feedback always override this skill.