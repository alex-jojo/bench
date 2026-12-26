---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Starting Stock and Prerequisites
- **treat_core** requires no prerequisites. Can be applied directly to starting_stock (W12/R01).
- **form_core** requires **output:treat_core** as a prerequisite (W12/R02). If **output:treat_core** is missing from starting_stock, execute **treat_core** first. **form_core** also requires **output:activate_joint** as a prerequisite (W12/R11: replacing activate_joint with shaped_joint caused failure).
- **shape_joint** requires **output:activate_joint** in starting_stock or as a prior operation (W12/R04, W12/R12: failure without activate_joint).
- **calibrate_bench** requires **output:activate_joint** and **output:shape_joint** as prerequisites (W12/R06: sequential activation, shaping, then calibration).
- **package_unit** requires **output:assemble_unit** and **output:tune_unit** as prerequisites (W12/R16/R17: failures without these steps).
- **tune_unit** requires no prerequisites unless **output:tune_unit** is missing from starting_stock (W12/R05/R07: executed when absent).

### Acceptance Requirements
#### For **product-orion**:
- Required outputs: **form_core**, **assemble_unit**, **activate_joint**, **shape_joint**, **calibrate_bench**, **tune_unit**.
- If any of these are missing from starting_stock, execute the corresponding tool (e.g., **form_core** if **output:form_core** is absent).
- **package_unit** is not required for product-orion (W12/R05: succeeded without packaging).

#### For **delivery**:
- All **product-orion** requirements plus **package_unit** (W12/R08/R10: packaging precedes deliver).
- **deliver** is the terminal action (W12/R08/R10).

### Rejected Operations
- **form_core** fails if **output:activate_joint** is not available (W12/R11: replaced with shaped_joint caused failure).
- **shape_joint** fails without **output:activate_joint** (W12/R12: missing prerequisite).
- **calibrate_bench** fails without **output:activate_joint** and **output:shape_joint** (W12/R14: missing prerequisite).
- **package_unit** fails without **assemble_unit** and **tune_unit** (W12/R16/R17: missing prerequisites).

### Terminal Acceptance
- Use **finish_work_order** for **product-orion** (W12/R05/R07).
- Use **deliver** for **delivery** (W12/R08/R10).
- **inspect** reports available_outputs and completed operations (W12/R02/R12).

### Conflict Resolution
- **form_core** requires **output:activate_joint** (W12/R11) despite W12/R02 suggesting otherwise. Assume **output:activate_joint** was present in starting_stock but unmentioned in inspection.
- **product-orion** does not require **package_unit** (W12/R05), but **delivery** does (W12/R08/R20). W12/R19's rejection was due to missing **tune_unit**, not **package_unit**.
