# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` by completing core preparation, joint activation, and tuning steps in sequence.

## Possible Strategies
1. Execute core preparation (treat_core → form_core) to meet tuning prerequisites.
2. Activate and shape joints for functional components.
3. Calibrate the bench to ensure precision.
4. Finalize with tuning to produce the required output.

## Retrieved Lessons
- **Core Preparation**: Use `treat_core` and `form_core` to create a treated/formed core (from dependency-w04-r15).
- **Sequential Processing**: All steps must complete in order; skipping any step causes failure (from dependency-w04-r19).
- **Tuning Dependency**: `tune_unit` requires prior calibration and joint shaping (from dependency-w04-r15).

## Execution Checklist
- **Step 1**: Run `treat_core` to produce `output:treat_core`.
- **Step 2**: Run `form_core` to produce `output:form_core`.
- **Step 3**: Run `activate_joint` to produce `output:activate_joint`.
- **Step 4**: Run `shape_joint` using the activated joint to produce `output:shape_joint`.
- **Step 5**: Run `calibrate_bench` to produce `output:calibrate_bench`.
- **Step 6**: Run `tune_unit` to produce `output:tune_unit`.
- **Verification**: After each step, use `inspect` to confirm `available_outputs` include the newly produced item.
- **Final Check**: Ensure `episode_completed_operations` lists all steps in execution order.

## Cautions
- **Prerequisite Sensitivity**: Missing any step (e.g., skipping `form_core`) permanently scraps the workpiece.
- **Resource Limits**: 24 work units are available; 6 steps will consume 6 units, leaving 18 for potential retries.
- **Submission**: Use `finish_work_order` only after `output:tune_unit` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.