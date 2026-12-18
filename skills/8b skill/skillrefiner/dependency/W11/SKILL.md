---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `treat_core` is available in starting_stock if not processed.
- `activate_joint` is available in starting_stock if not processed.
- `form_core` requires `treat_core` (must be processed even if in starting_stock).
- `assemble_unit` requires `form_core` and `shape_joint`.
- `package_unit` requires `assemble_unit`.
- `deliver` requires `package_unit`.

### Required Operations
1. **treat_core** must be processed to satisfy prerequisites for `form_core`, even if present in starting_stock.
2. **form_core** requires `treat_core` (processed) as input.
3. **shape_joint** requires `activate_joint` if not in starting_stock; otherwise, skip.
4. **assemble_unit** requires `form_core` and `shape_joint` (both processed).
5. **package_unit** requires `assemble_unit` (processed).
6. **deliver** requires `package_unit` (processed).

### Exceptions
- If `treat_core` is in starting_stock, it must be explicitly processed before `form_core`.
- `calibrate_bench` and `tune_unit` are optional for product-orion acceptance but not required for other targets.
- `shape_joint` can bypass `activate_joint` if `activate_joint` is in starting_stock.

### Terminal Acceptance
- Submit via `deliver` only after `package_unit` is processed.
- `finish_work_order` is valid only for direct targets like `treat_core` or `form_core`.

### Conflicts
- Skipping `treat_core` processing (even if in starting_stock) leads to `missing_processing_prerequisite`.
- `assemble_unit` fails without `form_core` or `shape_joint`.

