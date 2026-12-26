---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Starting Stock and Prerequisites
- **output:form_core** is required if starting_stock lacks it (W11/R09). Requires no prerequisites.
- **output:treat_core** is required if starting_stock lacks it (W11/R10). Requires no prerequisites.
- **output:assemble_unit** requires **output:form_core** to be completed first (W11/R05). Does not require **output:treat_core**.
- **output:shape_joint** requires **output:activate_joint** to be present (W11/R12). Does not require **output:form_core** or **output:treat_core**.
- **output:calibrate_bench** requires **output:shape_joint** to be present (W11/R06). Does not require **output:tune_unit**.
- **output:tune_unit** requires **output:calibrate_bench** and **output:activate_joint** to be present (W11/R07). Does not require **output:form_core** or **output:treat_core**.
- **output:package_unit** requires **output:assemble_unit** to be present (W11/R16). Does not require **output:tune_unit**.

### Terminal Acceptance
- **product-orion** requires: {**output:shape_joint**, **output:calibrate_bench**, **output:tune_unit**, **output:package_unit**} completed in sequence, **output:form_core** if starting_stock lacks it, and **output:treat_core** if starting_stock lacks it (W11/R07, W11/R09, W11/R10).
- **deliver** requires **output:package_unit** to be completed (W11/R19). **output:package_unit** is mandatory for delivery acceptance.

### Rejected Operations
- Processing steps that produce outputs already present in starting_stock (e.g., **treat_core** in W11/R20) are invalid and cause irreversible scrapping.
- **shape_joint** fails if **output:activate_joint** is missing (W11/R12). **assemble_unit** fails if **output:form_core** is missing (W11/R13). **calibrate_bench** fails if **output:shape_joint** is missing (W11/R14). **tune_unit** fails if **output:calibrate_bench** or **output:activate_joint** are missing (W11/R15). **package_unit** fails if **output:assemble_unit** is missing (W11/R16).

### Conflicts and Exceptions
- **output:form_core** and **output:treat_core** are independent of **output:shape_joint**, **output:calibrate_bench**, and **output:tune_unit** unless explicitly required (W11/R05, W11/R10).
- **output:assemble_unit** and **output:package_unit** are independent of **output:treat_core** unless required for delivery (W11/R19).
- **output:shape_joint** and **output:calibrate_bench** are independent of **output:form_core** and **output:treat_core** unless required for delivery (W11/R07, W11/R10).