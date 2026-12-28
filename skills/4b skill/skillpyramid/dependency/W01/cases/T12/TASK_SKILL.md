# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of processing steps required to produce a qualified product-luma using pre-supplied components and minimal additional processing.

## Possible Strategies
Leverage pre-existing formed core, treated core, and activated joint. Sequence shape_joint, assemble_unit, tune_unit, and package_unit operations to generate required outputs. Submit via finish_work_order once all acceptance criteria are met.

## Retrieved Lessons
- **product-assembly-workflow**: Sequential processing of core treatment, forming, joint activation, shaping, assembly, calibration, tuning, and packaging.
- **dependency-w01-r05**: Pre-supplied treated core and activated joint eliminate redundant processing. Assemble_unit output fulfills product-luma target.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` using pre-supplied activated joint (output:activate_joint).  
2. **Assemble Unit**: Run `assemble_unit` with shaped joint and pre-supplied treated core (output:treat_core).  
3. **Tune Unit**: Run `tune_unit` on assembled unit.  
4. **Package Unit**: Run `package_unit` on tuned unit.  
5. **Submit**: Use `finish_work_order` to submit completed product-luma.  

**State Checks**:  
- Ensure `shape_joint` is completed before `assemble_unit`.  
- Verify `tune_unit` depends on `assemble_unit`.  
- Confirm `package_unit` requires `tune_unit`.  
- All required outputs (assemble_unit, package_unit, tune_unit) must be present before submission.  

## Cautions
- Do not reprocess pre-supplied outputs (e.g., `treat_core`, `activate_joint`).  
- Monitor work units (4 required for shape, assemble, tune, package).  
- If `calibrate_bench` is missing, skip it as pre-supplied calibrated fixture is available.  
- Inspect outputs via `inspect` before submission to confirm all acceptance rules are met.  

Current observations and environment feedback always override this skill.