# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly task targeting output:assemble_unit when starting stock includes output:treat_core.

## Possible Strategies
Execute sequential processing steps to fulfill prerequisites for assemble_unit, leveraging the already-present treated core output.

## Retrieved Lessons
- Assembly requires sequential completion of treat_core → form_core → activate_joint → shape_joint before assemble_unit (dependency-w07-r05)
- Inspection confirms available outputs and tracks progress (dependency-w07-r02)
- Missing prerequisites will fail assemble_unit even with partial processing (dependency-w07-r14)

## Execution Checklist
1. Use `inspect` to confirm output:treat_core is present in starting stock
2. If output:form_core is missing, run `form_core` (requires treat_core as input)
3. If output:activate_joint is missing, run `activate_joint` (requires form_core as input)
4. If output:shape_joint is missing, run `shape_joint` (requires activate_joint as input)
5. Once all prerequisites are met, run `assemble_unit` to produce output:assemble_unit
6. Use `finish_work_order` to submit the completed product

## Cautions
- Never repeat completed operations (will scrap the workpiece)
- Confirm all prerequisites are met before running assemble_unit
- Use `inspect` after each processing step to verify outputs
- Avoid assuming dependencies not explicitly confirmed by the environment

Current observations and environment feedback always override this skill.