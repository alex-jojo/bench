---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **form_core** is mandatory for any target requiring it, even if **treat_core** is present in starting_stock (W01/R02). Requires **activate_joint** and **shape_joint** as prerequisites.
- **treat_core** can be applied directly from starting_stock if available (W01/R01).
- **Target output** must be present in available_outputs (via processing or starting_stock). Submission via **finish_work_order** is mandatory when the target is validated.
- **product-nova** acceptance requires: **activate_joint**, **shape_joint**, **assemble_unit**, **tune_unit**. Starting_stock items **form_core**, **calibrate_bench**, **treat_core**, **package_unit** are not required for acceptance but may be used in optional workflows.
- **product-luma** acceptance requires: **assemble_unit**, **package_unit**.
- **Delivery** acceptance requires: **package_unit**.
- **tune_unit** is required for product orders. Its prerequisites (e.g., **activate_joint**, **shape_joint**, **form_core**, **treat_core**) must be explicitly available to avoid terminal failure.
- **assemble_unit** requires **form_core** and **treat_core**. **form_core** requires **activate_joint** and **shape_joint**.
- **calibrate_bench** is not mandatory for **product-nova** but may be part of workflows for other targets.

## Key Observations
- W01/R11: **form_core** failed despite **activate_joint** and **shape_joint** being available, suggesting **calibrate_bench** may also be a prerequisite (unresolved).
- W01/R15: **tune_unit** failed due to missing prerequisites, confirming its strict dependency on earlier steps.
- W01/R07: **product-nova** acceptance requires all four outputs (**activate_joint**, **shape_joint**, **assemble_unit**, **tune_unit**), with starting_stock items not explicitly required.
- W01/R08: **calibrate_bench** is part of workflows for delivery but not product-nova.

## Conflicts Resolved
- **form_core** is mandatory for targets requiring it, even if **treat_core** is present (W01/R02).
- **tune_unit** is required for product orders, with strict prerequisite dependencies (W01/R15).
- **product-nova** does not require **package_unit** or **calibrate_bench** (W01/R07).
