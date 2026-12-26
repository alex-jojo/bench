# Product-Luma Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by sequentially processing core components, activating joints, assembling units, and finalizing with calibration and packaging.

## Possible Strategies
Follow the product-creation-workflow to sequentially process the core, activate joints, assemble components, and finalize with calibration and packaging. Ensure all required outputs are generated in the correct order.

## Retrieved Lessons
- **product-creation-workflow**: Sequential core-joint-assembly process with mandatory calibration and packaging.
- **dependency-w01-r05**: Luma-specific processing requires core formation (form_core) and joint activation (activate_joint) followed by assembly (assemble_unit).
- **dependency-w01-r08**: Calibration (calibrate_bench) and packaging (package_unit) are critical for final acceptance, even if not explicitly listed in the acceptance rules.

## Execution Checklist
1. **treat_core**: Run the core-treatment station to produce treated core output.
2. **form_core**: Run the core-forming station to produce formed core output.
3. **activate_joint**: Run the joint-activation station to produce activated joint output.
4. **shape_joint**: Run the joint-shaping station to produce shaped joint output.
5. **assemble_unit**: Run the assembly station to produce assembly-station output.
6. **calibrate_bench**: Run fixture calibration to produce calibrated fixture output.
7. **tune_unit**: Run the tuning station to produce tuning-station output.
8. **package_unit**: Run the packaging station to produce packaging-station output.
9. **finish_work_order**: Submit the final product-luma for acceptance and end the work order.

## Cautions
- Ensure no redundant operations are performed; work units are limited, so prioritize critical steps.
- Calibration and packaging are mandatory for final acceptance, even if not explicitly listed in the acceptance rules.
- Verify all required outputs are present in available_outputs before submission.
- If any step fails or is skipped, the workpiece is scrapped, and the order ends.

Current observations and environment feedback always override this skill.