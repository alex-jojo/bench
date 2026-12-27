---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always inspect available_outputs and starting_stock before executing any tool.
2. Verify all required inputs for a tool are present in available_outputs using the inspect command.
3. Follow the sequence: activate_joint → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver.
4. Check starting_stock for activated_joint, formed_core, and treated_core before processing.
5. Use `inspect` after each step to confirm available_outputs match acceptance rules.
6. Submit only when all required outputs (e.g., package_unit) are confirmed with `finish_work_order`.

See references/workflow-patterns.md for detailed step-by-step workflow examples.
