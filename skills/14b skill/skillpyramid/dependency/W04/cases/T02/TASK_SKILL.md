# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-production for `output:tune_unit` when starting_stock is empty and no prerequisites are explicitly required.

## Possible Strategies
1. Directly execute `tune_unit` if no prerequisites are indicated (as per dependency-w04-r07).
2. Verify via inspection whether `calibrate_bench` is required (as suggested by dependency-w04-r15).
3. If `calibrate_bench` is missing, execute it before `tune_unit`.

## Retrieved Lessons
- **dependency-w04-r07** confirms direct `tune_unit` execution can succeed if `output:calibrate_bench` is already present in starting_stock. However, this case has no prior processing.
- **dependency-w04-r15** indicates `tune_unit` may require `calibrate_bench` as a hidden prerequisite, which must be explicitly verified.

## Execution Checklist
1. **Inspect** to confirm starting_stock contains no prior outputs.
2. If `output:calibrate_bench` is missing (likely), execute `calibrate_bench` to produce it.
3. Execute `tune_unit` to produce the required `output:tune_unit`.
4. **Inspect** again to confirm `output:tune_unit` is available in available_outputs.
5. Use `finish_work_order` to submit the result.

## Cautions
- Hidden dependencies (like `calibrate_bench`) may exist even if not explicitly stated. Always verify via inspection before executing `tune_unit`.
- Repeating any operation after success will permanently scrap the workpiece.
- Ensure `work_units` are sufficient for all required steps (minimum 2 units: 1 for `calibrate_bench`, 1 for `tune_unit`).

Current observations and environment feedback always override this skill.