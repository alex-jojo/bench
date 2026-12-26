# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` (tuning-station output) by validating prerequisites and executing the tuning station when all required components are already present in starting stock.

## Possible Strategies
Directly execute the tuning station after confirming all prerequisites are satisfied through core-formation validation checks, as the starting stock already contains required components like `output:assemble_unit`, `output:treat_core`, and `output:shape_joint`.

## Retrieved Lessons
- **dependency-w05-r16**: Prerequisite Validation for Tuning-Station Output with Core Formation Dependency Check: Confirms that even if components appear complete, validation is mandatory to avoid `missing_processing_prerequisite` errors.
- **dependency-w05-r17**: Provisional Skill: Tuning-Station Output Production with Prerequisite Validation: Shows that prior steps like `form_core → activate_joint → shape_joint → assemble_unit` are insufficient without explicit validation.

## Execution Checklist
1. **Inspect** the workpiece to confirm `available_outputs` includes `output:assemble_unit`, `output:treat_core`, `output:shape_joint`, `output:activate_joint`, and `output:form_core` from starting stock.
2. **Reuse** the `core-formation-prerequisite-validation` skill to verify all dependencies for `tune_unit` are met (even if not explicitly listed in `tune_unit`'s tool description).
3. **Execute** `tune_unit` only after validation confirms no missing prerequisites.
4. **Submit** via `finish_work_order` once `output:tune_unit` is confirmed in `available_outputs`.

## Cautions
- Do not skip prerequisite validation even if all components appear present in starting stock; the `tune_unit` tool may have unlisted dependencies.
- Repeating `tune_unit` after failure will scrap the workpiece permanently.
- Ensure `core-formation-prerequisite-validation` is executed before `tune_unit` to avoid irreversible errors.

Current observations and environment feedback always override this skill.