# Product Delivery Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential product assembly with interdependent output requirements to meet delivery acceptance rules for a qualified product.

## Possible Strategies
Follow the proven workflow from dependency-w01-r09 and product-assembly-workflow: form core, activate/shape joints, assemble, calibrate, tune, package, and deliver. Use inspection after each step to confirm output availability.

## Retrieved Lessons
- **sequential-product-assembly-schema**: Confirms interdependent output requirements for core, joints, calibration, assembly, tuning, and packaging.
- **product-assembly-workflow**: Validates the prerequisite sequence for product-nova (form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit).
- **dependency-w01-r09**: Highlights resource constraints (24 work units, 32 calls) and confirms delivery requires all outputs from form_core through package_unit.
- **dependency-w01-r08**: Demonstrates deliver submission after completing shape_joint, assemble_unit, calibrate_bench, tune_unit, and package_unit.

## Execution Checklist
1. **Inspect** initial stock to confirm no outputs are available.
2. **form_core** (consumes 1 work unit, 1 call) → **inspect** for output:form_core.
3. **activate_joint** (1 work unit, 1 call) → **inspect** for output:activate_joint.
4. **shape_joint** (1 work unit, 1 call) → **inspect** for output:shape_joint.
5. **assemble_unit** (1 work unit, 1 call) → **inspect** for output:assemble_unit.
6. **calibrate_bench** (1 work unit, 1 call) → **inspect** for output:calibrate_bench.
7. **tune_unit** (1 work unit, 1 call) → **inspect** for output:tune_unit.
8. **package_unit** (1 work unit, 1 call) → **inspect** for output:package_unit.
9. **deliver** (0 work units, 1 call) after confirming all required outputs are present.

## Cautions
- Strict dependency ordering required: Repeating or skipping steps will scrap the workpiece.
- Work units (24) and calls (32) are limited; avoid redundant operations.
- Use **inspect** after each step to confirm outputs before proceeding.
- Deliver can only be used after all required outputs (form_core, activate_joint, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) are validated.

Current observations and environment feedback always override this skill.