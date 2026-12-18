

## Required Output Dependencies
- **product-solis** requires `output:assemble_unit` and `output:package_unit`
- **product-luma** requires `output:form_core` and `output:package_unit`
- **assemble_unit** requires `output:form_core` and `output:treat_core`

## Submission Rule
Use `finish_work_order` only when all required outputs for the target are present in `available_outputs`.

## Processing Step Order
- Processing must follow fixed acceptance rules: `activate_joint` → `shape_joint` → `assemble_unit` → [optional: `tune_unit`, `package_unit`] for delivery tasks. Disrupting this order (e.g., skipping `shape_joint`) leads to task failure.

## Submission Tool Selection
- If task requires 'product-luma' or 'product-solis', use `finish_work_order` as submission tool after completing `activate_joint`, `shape_joint`, and `assemble_unit`.
- If task requires 'delivered', use `deliver` as submission tool after completing `activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`, and `package_unit`.

## Rule: package_unit prerequisites
- **Condition**: `assemble_unit` and `tune_unit` must be completed
- **Effect**: `package_unit` can be executed
- **Precedence**: Requires both outputs in available_outputs
