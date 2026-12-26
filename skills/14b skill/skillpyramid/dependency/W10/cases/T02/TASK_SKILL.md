# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing a product-luma with strict sequential dependencies and resource constraints, ensuring all required outputs are generated efficiently.

## Possible Strategies
Follow the verified workflow from dependency-w10-r05: Form core → Assemble unit → Submit. Avoid unnecessary steps like calibration or packaging, which are not required for product-luma acceptance.

## Retrieved Lessons
- **dependency-w10-r05**: Confirmed that product-luma requires `form_core` and `assemble_unit` outputs, with submission via `finish_work_order`.
- **manufacturing-sequential-dependency-workflow**: Emphasizes strict sequence adherence and resource management.
- **manufacturing-workflow-sequential-processing**: Highlights validation of intermediate outputs through inspection.

## Execution Checklist
1. **Inspect** the starting stock to confirm no outputs are present.
2. **Run `form_core`** to generate `output:form_core` (costs 1 work unit).
3. **Run `assemble_unit`** to generate `output:assemble_unit` (costs 1 work unit).
4. **Inspect** again to verify both required outputs are available in `available_outputs`.
5. **Submit** via `finish_work_order` when all acceptance criteria are satisfied.

## Cautions
- Avoid repeating operations like `form_core` or `assemble_unit` to prevent scrapping the workpiece.
- Do not assume any pre-existing outputs in starting_stock (none are listed).
- Ensure work units are sufficient for processing steps (24 available units allow for 24 steps, but only 2 are needed here).
- Do not include unnecessary steps like `calibrate_bench` or `package_unit` for product-luma.

Current observations and environment feedback always override this skill.