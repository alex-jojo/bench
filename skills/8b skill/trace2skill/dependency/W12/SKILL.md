# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock contains pre-existing outputs (e.g., 'output:activate_joint', 'output:treat_core') to avoid redundant processing. Follow the sequence: treat_core → shape_joint → calibrate_bench → tune_unit → form_core → assemble_unit → package_unit → deliver. Confirm all required outputs exist in available_outputs before each tool call. Use deliver only when process_score is 1.0 and task_success is true. Always inspect available_outputs before submission to validate completeness against the target's acceptance rule.


## Critical Workflow Steps

1. Inspect starting_stock for pre-existing outputs (e.g., 'output:activate_joint', 'output:treat_core')
2. Execute tools in this order: treat_core, shape_joint, calibrate_bench, tune_unit, form_core, assemble_unit, package_unit
3. Validate all required outputs exist in available_outputs before delivery
4. Use deliver tool only when process_score is 1.0 and task_success is true
5. Cross-check completed operations against the target's acceptance rule
6. Maintain resource awareness to avoid unnecessary work unit consumption

See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed sequence examples

## File references/workflow-patterns.md

## Proven Processing Sequences
For product-orion:
1. form_core
2. assemble_unit
3. activate_joint
4. shape_joint
5. calibrate_bench
6. tune_unit
7. finish_work_order

Always verify starting_stock contains pre-supplied outputs like treated_core.

