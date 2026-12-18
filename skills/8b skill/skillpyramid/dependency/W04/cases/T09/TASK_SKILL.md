# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core preparation, joint activation, calibration, assembly, tuning, packaging, and final delivery in the required sequence while monitoring resource constraints.

## Possible Strategies
1. Execute core preparation (treat_core → form_core)
2. Perform joint activation (activate_joint → shape_joint)
3. Calibrate the bench (calibrate_bench)
4. Assemble the unit (assemble_unit) using core and joint outputs
5. Tune the unit (tune_unit)
6. Package the unit (package_unit) before delivery
7. Submit the product for delivery (deliver)

## Retrieved Lessons
- **Core Preparation**: Treat core before forming core (treat_core → form_core) to ensure material readiness.
- **Joint Activation**: Activate joint before shaping joint (activate_joint → shape_joint) for proper functionality.
- **Calibration**: Calibrate bench (calibrate_bench) as a prerequisite for assembly.
- **Packaging Requirement**: Package unit (package_unit) must precede delivery (deliver) to meet delivery acceptance rules.
- **Sequential Dependency**: All steps must be completed in order to avoid scrapping the workpiece.

## Execution Checklist
1. **Core Preparation**:
   - Execute `treat_core` to produce `output:treat_core`
   - Execute `form_core` to produce `output:form_core`
   - Verify `output:treat_core` and `output:form_core` are available

2. **Joint Activation**:
   - Execute `activate_joint` to produce `output:activate_joint`
   - Execute `shape_joint` to produce `output:shape_joint`
   - Verify `output:activate_joint` and `output:shape_joint` are available

3. **Calibration**:
   - Execute `calibrate_bench` to produce `output:calibrate_bench`
   - Verify `output:calibrate_bench` is available

4. **Assembly**:
   - Execute `assemble_unit` requiring `output:form_core`, `output:treat_core`, and `output:calibrate_bench`
   - Verify `output:assemble_unit` is available

5. **Tuning**:
   - Execute `tune_unit` to produce `output:tune_unit`
   - Verify `output:tune_unit` is available

6. **Packaging**:
   - Execute `package_unit` to produce `output:package_unit`
   - Verify `output:package_unit` is available

7. **Delivery**:
   - Execute `deliver` with all required outputs: `output:form_core`, `output:treat_core`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`
   - Confirm delivery acceptance with `process_score:1.0`

## Cautions
- **Resource Constraints**: 24 work units and 32 calls are available; ensure efficient use to avoid premature exhaustion.
- **Strict Order**: Reordering steps (e.g., skipping packaging) will result in failed delivery and workpiece scrapping.
- **Output Verification**: Always confirm outputs are available via `inspect` before proceeding to the next step.
- **No Redundant Processing**: Avoid repeating completed operations, as this permanently scraps the workpiece.
- **Submission Tool**: Use `deliver` only when all required outputs are available and verified.

Current observations and environment feedback always override this skill.