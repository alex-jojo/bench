# Product-Luma Assembly, Tuning, and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of processing steps required to produce a qualified product-luma, leveraging pre-supplied core and joint outputs.

## Possible Strategies
1. **Process shape_joint** using the pre-supplied activated joint.
2. **Assemble unit** using shaped joint and pre-supplied formed core.
3. **Calibrate bench** to meet product acceptance rules.
4. **Tune unit** to finalize assembly.
5. **Package unit** for delivery.
6. **Submit** via `finish_work_order` when all outputs are confirmed.

## Retrieved Lessons
- **product-assembly-workflow**: Sequential processing of core treatment, forming, joint activation, shaping, assembly, calibration, tuning, and packaging.
- **dependency-w01-r05**: Pre-supplied treated core and activated joint eliminate reprocessing. Assembly alone satisfies product-luma acceptance.
- **dependency-w01-r18**: Product-luma requires all outputs in its acceptance rule, including calibration and tuning.

## Execution Checklist
1. **Shape joint** using `shape_joint` (requires activated joint from starting stock).
2. **Assemble unit** using `assemble_unit` (requires shaped joint and formed core from starting stock).
3. **Calibrate bench** using `calibrate_bench` (required for product acceptance).
4. **Tune unit** using `tune_unit` (final step before packaging).
5. **Package unit** using `package_unit` (final packaging step).
6. **Inspect** to verify all required outputs (`assemble_unit`, `tune_unit`, `package_unit`, `calibrate_bench`) are present.
7. **Submit** via `finish_work_order` when inspection confirms completion.

## Cautions
- Missing prerequisites (e.g., shape_joint, calibrate_bench) will scrap the workpiece.
- Ensure all outputs in the product-luma acceptance rule are present before submission.
- Work units are consumed sequentially; avoid redundant steps.
- Pre-supplied outputs (treated core, activated joint, formed core) must be used as-is, not reprocessed.
- Inspection is critical to confirm all required outputs are available before submission.

Current observations and environment feedback always override this skill.