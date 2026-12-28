# Product Assembly Qualification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of processing steps required to produce a qualified product using pre-supplied core and joint components, ensuring all intermediate outputs are generated in defined order.

## Possible Strategies
Leverage pre-processed core (treated_core, formed_core) and joint (activated_joint, shaped_joint) components to complete assembly, calibration, tuning, and packaging sequences required for product qualification.

## Retrieved Lessons
- **product-assembly-workflow**: Core sequence reference (treat_core → form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit)
- **dependency-w01-r05**: Pre-processed component handling (treated_core, shaped_joint, formed_core, activated_joint are pre-supplied)
- **dependency-w01-r09**: Assembly workflow pattern (assemble_unit → calibrate_bench → tune_unit → package_unit)

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using pre-supplied activated_joint and shaped_joint.  
2. **Calibrate Bench**: Run `calibrate_bench` to prepare for tuning.  
3. **Tune Unit**: Run `tune_unit` on the assembled unit.  
4. **Package Unit**: Run `package_unit` to finalize the product.  
5. **Deliver**: Submit the packaged product via `deliver` only after all required outputs are confirmed.  

**State Checks**:  
- Confirm `assemble_unit` output is available before proceeding.  
- Verify `calibrate_bench` is completed before `tune_unit`.  
- Ensure `package_unit` is executed before submission.  

**Decision Points**:  
- If `inspect` reveals missing outputs, resequence steps or reprocess prerequisites.  
- If `deliver` fails, recheck all required outputs and retry packaging.  

## Cautions
- **Pre-Processed Components**: Verify treated_core, shaped_joint, formed_core, and activated_joint are available before starting.  
- **Minimal Calls**: Prioritize efficiency to avoid unnecessary steps.  
- **Output Verification**: Ensure all required outputs (assemble_unit, calibrate_bench, tune_unit, package_unit) are present before delivery.  
- **Irreversible Steps**: Skipping or misordering steps may invalidate the product qualification.  

Current observations and environment feedback always override this skill.