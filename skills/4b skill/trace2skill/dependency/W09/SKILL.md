---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before executing any processing step:
1. Verify all required inputs are available in available_outputs or starting_stock
2. Check tool-specific acceptance rules for required outputs
3. Reuse preexisting outputs from starting_stock or previous steps
4. Only process missing outputs when absolutely necessary

Always start with `inspect` to confirm available outputs and prerequisites. Follow the standardized processing order: activate_joint → shape_joint → calibrate_bench → tune_unit → package_unit. Complete each output before proceeding.

Use `finish_work_order` for final submission when the workpiece meets acceptance criteria. Avoid redundant processing of already available outputs. Inspect after each processing step to verify available outputs and completed operations.
