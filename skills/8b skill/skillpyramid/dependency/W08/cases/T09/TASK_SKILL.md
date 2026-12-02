# Product Delivery Workflow with Core Treatment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential workflow to produce a deliverable product through core treatment, joint shaping, assembly, calibration, tuning, and packaging steps.

## Possible Strategies
1. Start with core formation and treatment as foundational steps
2. Proceed to joint shaping and unit assembly
3. Complete calibration and tuning for quality
4. Package the unit for delivery
5. Verify all required outputs before final submission

## Retrieved Lessons
- **Core Treatment First**: Always treat the core before shaping joints (from dependency-w08-r09)
- **Sequential Dependency**: Maintain order between core operations, assembly, and packaging (from dependency-w08-r08)
- **Resource Management**: Prioritize critical steps that consume work units (from dependency-w08-r10)

## Execution Checklist
1. **Form Core** - Run `form_core` to produce `output:form_core` (consumes 1 work unit)
2. **Treat Core** - Run `treat_core` to produce `output:treat_core` (consumes 1 work unit)
3. **Shape Joint** - Run `shape_joint` to produce `output:shape_joint` (consumes 1 work unit)
4. **Assemble Unit** - Run `assemble_unit` to produce `output:assemble_unit` (consumes 1 work unit)
5. **Calibrate Bench** - Run `calibrate_bench` to produce `output:calibrate_bench` (consumes 1 work unit)
6. **Tune Unit** - Run `tune_unit` to produce `output:tune_unit` (consumes 1 work unit)
7. **Package Unit** - Run `package_unit` to produce `output:package_unit` (consumes 1 work unit)
8. **Final Inspection** - Run `inspect` to verify all outputs are available
9. **Deliver Product** - Run `deliver` to submit the completed product

## Cautions
- Do not skip packaging step as it's required for delivery
- Monitor remaining work units (24 available) and calls (32 available)
- Repeating any operation after completion scraps the workpiece
- Ensure all prerequisites are met before proceeding to next step
- Verify `output:package_unit` is present before submission

Current observations and environment feedback always override this skill.