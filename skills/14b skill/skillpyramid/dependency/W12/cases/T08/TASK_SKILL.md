# Product-Orion Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product assembly for product-orion when core and joint components are partially preprocessed

## Possible Strategies
Verify pre-existing components, identify missing processing steps, execute required operations in logical sequence, and finalize with submission

## Retrieved Lessons
- Core-Assembly Sequence for Product-orion (dependency-w12-r05): Confirms required sequence includes form_core → assemble_unit → activate_joint → shape_joint → calibrate_bench → tune_unit
- Product-orion Assembly Workflow (dependency-w12-r19): Highlights need for all required outputs including assemble_unit and package_unit
- Product-orion Assembly Workflow (dependency-w12-r07): Validates sequence requiring tune_unit → treat_core → form_core → assemble_unit

## Execution Checklist
1. Confirm availability of pre-stocked outputs: treated core, formed core, activated joint, shaped joint
2. Execute assemble_unit to generate output:assemble_unit
3. Execute calibrate_bench to generate output:calibrate_bench
4. Execute tune_unit to generate output:tune_unit
5. Execute package_unit to generate output:package_unit
6. Use inspect to verify all required outputs are present
7. Submit completed product via finish_work_order

## Cautions
- Avoid redundant processing of already completed outputs (e.g., form_core, activate_joint)
- Ensure work_units are sufficient for required operations (4 units needed for remaining steps)
- Maintain proper operation order to prevent scrapping (e.g., do not repeat completed steps)
- Verify submission tool compatibility with final product (finish_work_order is explicitly specified)

Current observations and environment feedback always override this skill.