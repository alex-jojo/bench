---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Starting Stock**: `output:activate_joint` is available. All other outputs must be generated via processing.
- **form_core**: Required if `output:form_core` is needed in target acceptance. Requires `output:treat_core` as input. If `output:treat_core` is not in starting_stock, execute `treat_core`.
- **shape_joint**: Requires `output:activate_joint` (from starting_stock or via `activate_joint`). If `output:shape_joint` is in target acceptance, execute `shape_joint` when `output:activate_joint` is available.
- **assemble_unit**: Requires `output:form_core` and `output:calibrate_bench`. Mandatory for `output:tune_unit` acceptance.
- **calibrate_bench**: Required if `output:tune_unit` is in target acceptance. Must be executed before `assemble_unit`.
- **tune_unit**: Requires `output:assemble_unit` and `output:calibrate_bench`. Mandatory for `output:tune_unit` acceptance.
- **package_unit**: Required for `product-vela` and `delivery` acceptance. Must be executed if target requires it.
- **finish_work_order**: Accepts `output:shape_joint` if `output:activate_joint` is present. Accepts `output:package_unit` for `product-vela`/`delivery` targets.
- **deliver**: Accepts `output:package_unit` for delivery acceptance. Requires all outputs in product-vela acceptance rules.

## Key Observations
- **W05/R11**: `form_core` failed due to missing prerequisite beyond `treat_core` and `activate_joint`, indicating additional hidden inputs.
- **W05/R15**: `calibrate_bench` failed due to unobserved prerequisite, suggesting dependency on prior steps not explicitly stated.
- **W05/R19**: `product-vela` acceptance failed due to missing `package_unit`, confirming its mandatory role.
- **W05/R18**: `package_unit` failed despite available outputs, indicating hidden prerequisites not captured in rules.

## Unresolved Dependencies
- `form_core` may require additional inputs beyond `treat_core` and `activate_joint` (W05/R11).
- `calibrate_bench` may depend on unobserved prerequisites (W05/R15).
- `package_unit` may require untested inputs not listed in acceptance rules (W05/R18).