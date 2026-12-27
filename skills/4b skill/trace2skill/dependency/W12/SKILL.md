# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order. **Always verify prerequisites before proceeding.** For validated sequence: form_core → assemble_unit → activate_joint → shape_joint → calibrate_bench → tune_unit → finish_work_order. Check starting stock for treat_core, form_core, and activate_joint. Inspect available_outputs after each operation. Do not repeat completed operations. Before submission, verify all acceptance rules are met using inspect.

Use deliver tool with work_order_id "w01-suite-W12-training-R09" when all outputs are present. Avoid redundant operations. After each processing step, confirm intermediate results via inspect.

- [prerequisite-checks](references/prerequisite-checks.md)


## File references/prerequisite-checks.md

# Prerequisite Checks
Detailed validation steps for acceptance rules and resource management.

