# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the tuning-station output (output:tune_unit) by following required processing steps and validate submission when all prerequisites are met.

## Possible Strategies
1. Execute prerequisite steps (activate_joint → shape_joint → calibrate_bench) before tuning.
2. Confirm output availability through inspection after each step.
3. Submit via finish_work_order only when output:tune_unit is confirmed.

## Retrieved Lessons
- From **dependency-w09-r07**: The sequence activate_joint → shape_joint → calibrate_bench → tune_unit is sufficient for producing the tuning-station output.
- From **sequential-prerequisite-fulfillment-for-product-assembly**: Ordered validation of outputs is required to avoid missing prerequisites.
- From **dependency-w09-r15**: Missing prerequisites for tune_unit may exist beyond the observed steps, requiring explicit verification.

## Execution Checklist
1. **Verify starting_stock**: Ensure no prior tuning-station output exists (inspect first).
2. **Execute activate_joint** (if not already completed).
3. **Execute shape_joint** (if not already completed).
4. **Execute calibrate_bench** (if not already completed).
5. **Execute tune_unit** to generate the required output.
6. **Inspect available_outputs** to confirm output:tune_unit is present.
7. **Submit** using finish_work_order when all prerequisites are satisfied.

## Cautions
- Repeating completed operations will permanently scrap the workpiece.
- Assume hidden prerequisites may exist; always validate output availability post-processing.
- Do not skip steps based on assumptions—use inspection to confirm each prerequisite is met.

Current observations and environment feedback always override this skill.