# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-product-delivery: Complete all required processing steps and submit a qualified product for delivery using minimal work units and calls.

## Possible Strategies
1. Start with core formation as foundational processing
2. Sequence treatment, shaping, and calibration operations
3. Finalize with assembly, tuning, and packaging
4. Verify all required outputs before delivery submission

## Retrieved Lessons
- Core formation (form_core) is a prerequisite for all downstream operations
- Sequential processing of treat_core, shape_joint, calibrate_bench, assemble_unit, tune_unit, and package_unit is required for qualification
- Delivery requires complete output set including form_core, treat_core, shape_joint, calibrate_bench, assemble_unit, tune_unit, and package_unit
- Form core output can be reused in delivery workflows when required

## Execution Checklist
1. Check starting_stock for existing outputs (initial state shows none present)
2. Execute `form_core` to produce output:form_core (consumes 1 work unit)
3. Execute `treat_core` to produce output:treat_core (consumes 1 work unit)
4. Execute `shape_joint` to produce output:shape_joint (consumes 1 work unit)
5. Execute `calibrate_bench` to produce output:calibrate_bench (consumes 1 work unit)
6. Execute `assemble_unit` to produce output:assemble_unit (consumes 1 work unit)
7. Execute `tune_unit` to produce output:tune_unit (consumes 1 work unit)
8. Execute `package_unit` to produce output:package_unit (consumes 1 work unit)
9. Use `inspect` to confirm all required outputs are present in available_outputs
10. Submit via `deliver` when all seven outputs are confirmed (consumes 0 work units)

## Cautions
- Single-use operations cannot be repeated - repeating any step will scrap the workpiece
- Work units are finite (24 available) and must be conserved
- Delivery requires all seven acceptance rule outputs to be present
- Operations must follow legal processing order (core formation must precede all downstream steps)
- Inspection must confirm completion before submission to avoid failed delivery attempts

Current observations and environment feedback always override this skill.