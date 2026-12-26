# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by executing required tools in sequence, reusing atomic operations for core/joint outputs

## Possible Strategies
Leverage pre-existing core and fixture outputs (formed core, calibrated fixture, activated joint, treated core) to perform essential assembly, packaging, and tuning steps in sequence, avoiding redundant processing

## Retrieved Lessons
- dependency-w01-r05: Product-Luma Assembly Sequence with Reuse (provides core assembly workflow)
- dependency-w01-r08: Assembly and Calibration Sequence for Product Delivery (offers calibration integration pattern)
- dependency-w01-r18: Core Treatment and Joint Shaping for Product-Luma Assembly (guides output reuse strategy)

## Execution Checklist
1. [inspect] Verify availability of pre-existing outputs: formed core, calibrated fixture, activated joint, treated core
2. If missing, [shape_joint] to produce shaped joint output
3. [assemble_unit] to generate assembled unit output
4. [tune_unit] to create tuned unit output
5. [package_unit] to complete packaging process
6. [finish_work_order] when all required outputs are available

## Cautions
- Avoid reprocessing already-present outputs (form_core, treat_core, calibrate_bench, activate_joint)
- Ensure work_units are sufficient for required operations (currently 24 available)
- Maintain correct operation order to prevent scrapping
- Do not repeat operations that have already been completed

Current observations and environment feedback always override this skill.