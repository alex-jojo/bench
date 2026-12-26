# Product-Nova Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-nova product using pre-existing treated core and activated joint outputs, while respecting single-use processing constraints

## Possible Strategies
1. Leverage pre-existing treated core and activated joint outputs
2. Sequence remaining required processing steps: form core, shape joint, assemble unit, tune unit
3. Submit via finish_work_order once all required outputs are present

## Retrieved Lessons
- From dependency-w07-r07: Product-nova requires form_core, treat_core, activate_joint, shape_joint, assemble_unit, and tune_unit outputs
- From sequential-product-assembly-delivery: Core preparation and joint processing must precede assembly and tuning
- From dependency-w07-r01: Direct treatment suffices when starting stock has required outputs

## Execution Checklist
1. [Inspect] Verify available_outputs contains:
   - output:treat_core (already present)
   - output:activate_joint (already present)
2. [Form Core] Execute form_core if output:form_core is missing
3. [Shape Joint] Execute shape_joint if output:shape_joint is missing
4. [Assemble Unit] Execute assemble_unit if output:assemble_unit is missing
5. [Tune Unit] Execute tune_unit if output:tune_unit is missing
6. [Inspect] Confirm all required outputs are present:
   - output:form_core
   - output:treat_core
   - output:activate_joint
   - output:shape_joint
   - output:assemble_unit
   - output:tune_unit
7. [Submit] Use finish_work_order to complete the work order

## Cautions
- Avoid reprocessing completed steps (single-use constraint)
- Ensure sufficient work_units for all required operations (current allocation: 24 units)
- Verify submission tool compatibility with product-nova acceptance rules
- Do not attempt package_unit or calibrate_bench unless explicitly required by acceptance rules

Current observations and environment feedback always override this skill.