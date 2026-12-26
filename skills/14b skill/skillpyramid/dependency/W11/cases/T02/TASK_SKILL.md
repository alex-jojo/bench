# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by validating prerequisites and executing required processing steps when the starting stock contains only the `output:activate_joint`.

## Possible Strategies
1. Confirm if `output:tune_unit` is already available via inspection.
2. If missing, execute prerequisite steps (`form_core` → `treat_core` → `assemble_unit` → `shape_joint`) to satisfy the acceptance rule.
3. Execute `tune_unit` after prerequisite steps.
4. Submit via `finish_work_order` once `output:tune_unit` is validated.

## Retrieved Lessons
- **dependency-w11-r15**: The `tune_unit` tool requires untested prerequisites (e.g., `calibrate_bench` or specific sequencing) beyond the steps `treat_core` → `form_core` → `activate_joint` → `assemble_unit` → `shape_joint`.
- **dependency-w11-r20**: Direct submission is valid if `output:tune_unit` is already present; otherwise, avoid redundant processing.
- **workflow-composition-for-output-production**: Ensure dependencies are satisfied in sequence and inspect after each step to confirm outputs.

## Execution Checklist
1. **Inspect** to confirm `output:tune_unit` is already available in `available_outputs`.
2. If `output:tune_unit` is missing:
   - **Form Core** using `form_core` (requires 1 work unit).
   - **Treat Core** using `treat_core` (requires 1 work unit).
   - **Assemble Unit** using `assemble_unit` (requires 1 work unit).
   - **Shape Joint** using `shape_joint` (requires 1 work unit).
   - **Execute Tune Unit** using `tune_unit` (requires 1 work unit).
3. **Inspect** again to confirm `output:tune_unit` is generated.
4. **Submit** using `finish_work_order` to complete the work order.

## Cautions
- Repeating any completed operation (e.g., `form_core` again) will permanently scrap the workpiece.
- Ensure sufficient `work_units` (minimum 5 required for full processing sequence).
- If `calibrate_bench` or other tools are prerequisites, they must be executed before `tune_unit` (untested but inferred from failure cases).
- Do not assume `output:tune_unit` is valid without explicit confirmation via `inspect`.

Current observations and environment feedback always override this skill.