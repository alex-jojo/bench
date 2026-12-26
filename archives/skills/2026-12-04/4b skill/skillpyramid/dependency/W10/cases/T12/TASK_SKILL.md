# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate sequential tool-based processing to produce a qualified product-luma through core-forming, joint-shaping, calibration, assembly, tuning, and packaging, leveraging pre-existing activated joint and treated core outputs.

## Possible Strategies
1. **Core Formation**: Use `form_core` to generate the formed core output from the pre-supplied treated core.
2. **Joint Shaping**: Run `shape_joint` after activating the joint (already present in starting stock).
3. **Bench Calibration**: Perform `calibrate_bench` to produce the calibrated fixture output.
4. **Unit Assembly**: Execute `assemble_unit` to create the assembly-station output using the formed core and treated core.
5. **Unit Tuning**: Use `tune_unit` to achieve the tuning-station output.
6. **Final Packaging**: Complete `package_unit` to generate the packaging-station output.
7. **Delivery Submission**: Use `finish_work_order` to submit the fully assembled product when all required outputs are present.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Sequential tool ordering ensures all required outputs are generated in a defined order.
- **dependency-w10-r09**: Pre-existing outputs (activated joint, treated core) eliminate the need for redundant processing.
- **dependency-w10-r05**: Resource management confirms that `form_core` and `assemble_unit` are sufficient to produce a qualified product-luma.

## Execution Checklist
- **Form Core**: Run `form_core` to generate `output:form_core` (requires `output:treat_core` from starting stock).
- **Shape Joint**: Run `shape_joint` (requires `output:activate_joint` from starting stock).
- **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
- **Assemble Unit**: Run `assemble_unit` to create `output:assemble_unit` (requires `output:form_core` and `output:treat_core`).
- **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.
- **Package Unit**: Run `package_unit` to generate `output:package_unit`.
- **Submit**: Use `finish_work_order` to submit the product-luma when all required outputs are present.

## Cautions
- Ensure `form_core` and `shape_joint` are executed before `assemble_unit` to meet dependency requirements.
- Monitor work_units and remaining_calls to avoid exceeding limits.
- Avoid skipping `calibrate_bench` or `tune_unit` if they are part of the product acceptance rules.
- Verify all required outputs (`output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present before submission.