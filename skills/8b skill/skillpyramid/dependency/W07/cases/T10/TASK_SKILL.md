# Product Delivery Workflow (Treated Core Available)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product when the treated core is already present in starting stock, requiring sequential processing of joint shaping, activation, assembly, calibration, tuning, packaging, and final delivery.

## Possible Strategies
1. **Form Core**: Use `form_core` directly from the pre-existing `treat_core` in starting stock
2. **Joint Processing**: Execute `shape_joint` and `activate_joint` to prepare joints for assembly
3. **Assembly**: Use `assemble_unit` with formed core and shaped/activated joints
4. **Calibration**: Run `calibrate_bench` to ensure precision
5. **Finalization**: Execute `tune_unit` and `package_unit` for functional readiness
6. **Delivery**: Submit via `deliver` when all required outputs are available

## Retrieved Lessons
- **Direct Core Formation**: When `treat_core` is present, `form_core` can be executed directly without intermediate steps (from dependency-w07-r02)
- **Sequential Dependency**: All processing must follow the defined order to meet delivery acceptance rules (from product-delivery-workflow)
- **Resource Management**: Requires 24 work units for full workflow (from task instruction)

## Execution Checklist
1. **Confirm Treated Core Availability**  
   - Use `inspect` to verify `output:treat_core` is present in starting stock

2. **Form Core**  
   - Execute `form_core` (cost: 1 work unit)  
   - Verify `output:form_core` appears in `available_outputs` via `inspect`

3. **Shape Joint**  
   - Run `shape_joint` (cost: 1 work unit)  
   - Confirm `output:shape_joint` is available

4. **Activate Joint**  
   - Execute `activate_joint` (cost: 1 work unit)  
   - Validate `output:activate_joint` in `available_outputs`

5. **Assemble Unit**  
   - Perform `assemble_unit` using `form_core` and shaped/activated joints (cost: 1 work unit)  
   - Check `output:assemble_unit` via `inspect`

6. **Calibrate Bench**  
   - Run `calibrate_bench` (cost: 1 work unit)  
   - Ensure `output:calibrate_bench` is available

7. **Tune Unit**  
   - Execute `tune_unit` (cost: 1 work unit)  
   - Verify `output:tune_unit` in `available_outputs`

8. **Package Unit**  
   - Run `package_unit` (cost: 1 work unit)  
   - Confirm `output:package_unit` is available

9. **Final Delivery**  
   - Use `deliver` when all required outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present  
   - Verify `deliver` succeeds with remaining calls > 0

## Cautions
- **Treated Core Dependency**: Cannot skip `form_core` if `treat_core` is present; this is a critical prerequisite
- **Sequential Execution**: Disrupting order (e.g., skipping calibration) invalidates delivery acceptance
- **Resource Limits**: 24 work units required for full workflow; monitor remaining calls
- **Prerequisite Checks**: Always use `inspect` before processing to avoid redundant operations
- **Submission**: Only use `deliver` when all required outputs are confirmed in `available_outputs`