# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential product assembly and delivery when starting stock contains treated core output but requires additional processing steps to meet delivery acceptance rules.

## Possible Strategies
Execute minimal required processing steps in dependency order, leveraging existing treated core output, then submit via deliver tool. Key steps include form_core, joint activation/shaping, assembly, calibration, tuning, packaging, and final delivery.

## Retrieved Lessons
- **sequential-product-assembly-schema**: Provides framework for interdependent output requirements (e.g., form_core → activate_joint → assemble_unit)
- **dependency-w01-r09**: Guides handling of pre-existing outputs in processing chains (treated core is present but form_core must be generated)
- **product-assembly-workflow**: Establishes sequential execution patterns for assembly tasks (calibrate_bench must precede assemble_unit)

## Execution Checklist
1. **Inspect** available outputs to confirm starting stock contains `output:treat_core` and identify missing dependencies
2. **Form Core** if `output:form_core` is not present (required for product assembly)
3. **Activate Joint** to produce `output:activate_joint`
4. **Shape Joint** to produce `output:shape_joint`
5. **Assemble Unit** to produce `output:assemble_unit`
6. **Calibrate Bench** to produce `output:calibrate_bench` (must precede assembly)
7. **Tune Unit** to produce `output:tune_unit`
8. **Package Unit** to produce `output:package_unit` (final preparation step)
9. **Deliver** via `deliver` tool when all required outputs are present

## Cautions
- Processing steps are single-use and irreversible (repeating any operation scraps the workpiece)
- Must avoid repeating completed operations (inspect first to confirm prerequisites)
- Work units are limited (24 available; 7 steps will consume 7 units)
- Delivery requires all acceptance rule outputs to be present (verify via inspect before submitting)

Current observations and environment feedback always override this skill.