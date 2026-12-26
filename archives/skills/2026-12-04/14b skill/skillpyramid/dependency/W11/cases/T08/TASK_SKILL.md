# Product-Orion Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-orion by validating prerequisites and executing required assembly/tuning steps when core and joint components are pre-processed but final steps remain unexecuted.

## Possible Strategies
1. Validate starting_stock components using inspection
2. Execute assemble_unit to combine pre-processed components
3. Execute tune_unit for final calibration
4. Submit via finish_work_order when all criteria are satisfied

## Retrieved Lessons
- From **dependency-w11-r18**: Product-orion requires explicit completion of assemble_unit and tune_unit steps beyond pre-processed components
- From **validate-processing-prerequisites**: Must verify inputs before executing operations to avoid irreversible failures
- From **dependency-w11-r20**: Direct submission is only valid if target output is explicitly present in starting_stock (not applicable here)

## Execution Checklist
1. Use `inspect` to confirm available_outputs contains:
   - treated_core (from starting_stock)
   - activated_joint (from starting_stock)
   - formed_core (from starting_stock)
   - shaped_joint (from starting_stock)
   - but does not contain assemble_unit or tune_unit outputs

2. [reuse skill: validate-processing-prerequisites] to confirm assemble_unit prerequisites are met (no redundant operations)

3. Execute `assemble_unit` to produce output:assemble_unit

4. Use `inspect` to confirm output:assemble_unit is available

5. [reuse skill: validate-processing-prerequisites] to confirm tune_unit prerequisites are met

6. Execute `tune_unit` to produce output:tune_unit

7. Use `inspect` to confirm all required outputs for product-orion are present:
   - output:assemble_unit
   - output:tune_unit
   - all starting_stock components

8. Submit via `finish_work_order` when all required outputs are confirmed

## Cautions
- Avoid reprocessing outputs already present in starting_stock (e.g., treat_core, activate_joint)
- Ensure sufficient work_units (24 available) for required operations
- Verify assemble_unit and tune_unit prerequisites before execution to prevent irreversible failures
- Do not submit via finish_work_order unless all product-orion acceptance criteria are explicitly confirmed

Current observations and environment feedback always override this skill.