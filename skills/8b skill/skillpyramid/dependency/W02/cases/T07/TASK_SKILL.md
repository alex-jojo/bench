# Product Delivery Sequence with Sequential Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential processing steps to produce and deliver a qualified product using available starting stock and validated dependencies.

## Possible Strategies
1. Validate starting stock contains required inputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`)
2. Execute calibration (`calibrate_bench`) before assembly
3. Assemble unit using calibrated fixture and pre-formed core
4. Tune unit for quality assurance
5. Package final product
6. Submit for delivery

## Retrieved Lessons
- **Core Formation**: `form_core` is already completed from pre-existing `treat_core` (dependency-w02-r02)
- **Sequential Validation**: Must follow `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` order (dependency-w02-r10)
- **Delivery Requirements**: All outputs must be available before using `deliver` tool (dependency-w02-r08)

## Execution Checklist
1. **Inspect Starting Stock**  
   - Confirm `form_core`, `treat_core`, `shape_joint`, `activate_joint` are present  
   - Use `inspect` to verify availability of all required inputs  

2. **Calibrate Fixture**  
   - Execute `calibrate_bench` to produce `calibrate_bench` output  
   - Verify calibration success via inspection  

3. **Assemble Unit**  
   - Run `assemble_unit` with calibrated fixture and pre-formed core  
   - Confirm assembly-station output is available  

4. **Tune Unit**  
   - Execute `tune_unit` to finalize adjustments  
   - Validate tuning-station output via inspection  

5. **Package Unit**  
   - Run `package_unit` to prepare for delivery  
   - Ensure packaging-station output is available  

6. **Deliver Product**  
   - Use `deliver` tool when all required outputs are present  
   - Confirm submission meets delivery acceptance rules  

## Cautions
- **No Repeated Processing**: Avoid re-executing steps like `shape_joint` or `activate_joint` as they are already in starting stock  
- **Prerequisite Validation**: Always inspect before critical steps (e.g., `assemble_unit` requires `calibrate_bench`)  
- **Work Unit Management**: Monitor remaining work units (24 available) for required operations  
- **Submission Readiness**: Ensure all outputs in acceptance rule are available before using `deliver`  

Current observations and environment feedback always override this skill.