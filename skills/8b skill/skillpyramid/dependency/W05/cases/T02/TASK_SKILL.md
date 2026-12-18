# Product-Vela Formation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-vela by executing core treatment, joint activation, assembly, calibration, and tuning steps in sequence.

## Possible Strategies
1. Execute core treatment and formation using `treat_core` and `form_core` (2 work units total)
2. Shape and activate joints via `shape_joint` and `activate_joint` (1 work unit each)
3. Assemble unit with `assemble_unit` (1 work unit)
4. Calibrate bench with `calibrate_bench` (1 work unit)
5. Tune unit with `tune_unit` (1 work unit)
6. Submit via `finish_work_order` when all outputs are available

## Retrieved Lessons
- **Core Formation First**: Core treatment (`treat_core`) must precede joint activation and assembly (dependency-w05-r08)
- **Calibration Dependency**: Calibration (`calibrate_bench`) is required for product acceptance (dependency-w05-r19)
- **Work Unit Management**: Total 8 work units required for core formation, joint processing, and tuning (treat-core-formation)

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior processing has been performed
2. **Run Core Treatment**: 
   - Use `treat_core` to produce `output:treat_core` (consumes 2 work units)
3. **Form Core**: 
   - Execute `form_core` (consumes 1 work unit)
4. **Shape Joint**: 
   - Run `shape_joint` to generate `output:shape_joint` (1 work unit)
5. **Activate Joint**: 
   - Use `activate_joint` (1 work unit)
6. **Assemble Unit**: 
   - Run `assemble_unit` requiring `output:shape_joint` and `output:activate_joint` (1 work unit)
7. **Calibrate Bench**: 
   - Execute `calibrate_bench` (1 work unit)
8. **Tune Unit**: 
   - Run `tune_unit` requiring `output:assemble_unit` and `output:calibrate_bench` (1 work unit)
9. **Final Submission**: 
   - Use `finish_work_order` when all outputs (treat_core, shape_joint, assemble_unit, tune_unit) are available

## Cautions
- **Work Unit Limit**: 8 units required for core formation and joint processing; 24 units available
- **Prerequisite Checks**: Assemble_unit requires both shaped joint and activated joint
- **Calibration Timing**: Must occur before tuning but after core formation
- **No Repeats**: Reusing completed operations scraps the workpiece
- **Submission Tool**: Use `finish_work_order` instead of `deliver` for product-vela acceptance

Current observations and environment feedback always override this skill.