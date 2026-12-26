# Product Delivery Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using the activated joint from starting stock, followed by core processing, assembly, tuning, packaging, and delivery.

## Possible Strategies
1. **Core Processing**: Execute `form_core` and `treat_core` to generate foundational components.
2. **Assembly**: Use `assemble_unit` to integrate core and joint outputs.
3. **Tuning**: Run `tune_unit` to meet quality specifications.
4. **Packaging**: Package the finished product with `package_unit`.
5. **Delivery**: Submit the packaged product for acceptance via `deliver`.

## Retrieved Lessons
- **product-assembly-pattern**: Emphasizes sequential core, joint, and calibration steps, but calibration is omitted here due to missing prerequisites.
- **structured-sequential-product-assembly**: Reinforces the need for ordered processing to avoid missing prerequisites.

## Execution Checklist
1. **form_core**: Run core-forming station to produce `output:form_core`.
2. **treat_core**: Run core-treatment station to produce `output:treat_core`.
3. **assemble_unit**: Assemble components using `output:form_core` and `output:activate_joint`.
4. **tune_unit**: Tune the assembled unit to produce `output:tune_unit`.
5. **package_unit**: Package the tuned unit to produce `output:package_unit`.
6. **deliver**: Submit the packaged product for delivery acceptance.

**State Checks**:
- Ensure `form_core` and `treat_core` are completed before `assemble_unit`.
- Confirm `assemble_unit` is completed before `tune_unit`.
- Verify `tune_unit` is completed before `package_unit`.
- Check that all required outputs (`form_core`, `treat_core`, `assemble_unit`, `tune_unit`, `package_unit`) are present in `available_outputs`.

## Cautions
- Missing any prerequisite output (e.g., unprocessed core, missing joint) invalidates the workpiece.
- Monitor work units and remaining calls; each processing step consumes 1 work unit.
- Reorder independent operations (e.g., `calibrate_bench`, `tune_unit`) only if dependencies are met.
- If `tune_unit` fails due to missing prerequisites, recheck `assemble_unit` completion.