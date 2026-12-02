# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by completing all required processing steps when the treated core is already available in starting stock.

## Possible Strategies
1. Confirm the treated core is present from starting stock
2. Complete core preparation (form_core) as a prerequisite
3. Execute joint activation and shaping
4. Assemble unit with core and joints
5. Tune and package the product
6. Submit for delivery

## Retrieved Lessons
- **Dependency-w04-r20**: Delivery requires all outputs except the calibrated fixture. Ensure all required processing steps are completed before using `deliver`.
- **Dependency-w04-r10**: Core preparation (form_core) is mandatory for joint and assembly steps even if treat_core is present.
- **Dependency-w04-r16**: Packaging (`package_unit`) is required for delivery in this workflow.
- **Dependency-w04-r01**: Core preparation sequence must complete successfully before joint operations.

## Execution Checklist
1. **Verify starting stock**: Confirm `output:treat_core` is available via `inspect`  
2. **Form core**: Execute `form_core` to produce `output:form_core`  
3. **Activate joint**: Run `activate_joint` to produce `output:activate_joint`  
4. **Shape joint**: Execute `shape_joint` using activated joint to produce `output:shape_joint`  
5. **Tune unit**: Run `tune_unit` to produce `output:tune_unit`  
6. **Assemble unit**: Execute `assemble_unit` with shaped joint to produce `output:assemble_unit`  
7. **Package unit**: Run `package_unit` to produce `output:package_unit`  
8. **Final inspection**: Use `inspect` to confirm all outputs (`form_core`, `activate_joint`, `shape_joint`, `tune_unit`, `assemble_unit`, `package_unit`) are available  
9. **Submit delivery**: Execute `deliver` to complete the work order  

## Cautions
- **Missing steps**: Omitting any processing step (e.g., `package_unit`) will fail delivery acceptance  
- **Work unit limits**: Monitor remaining work units (starting at 24) to avoid premature resource exhaustion  
- **Order dependency**: Core preparation (`form_core`) must complete before joint operations  
- **No calibration**: Calibrated fixture (`calibrate_bench`) is not required for delivery in this workflow  
- **Submission only**: Use `deliver` when all required outputs are confirmed via `inspect`  

Current observations and environment feedback always override this skill.