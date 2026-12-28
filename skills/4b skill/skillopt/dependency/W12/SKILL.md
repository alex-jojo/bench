

### Submission Rule
If `required_output` is not fully present in `available_outputs`, then `finish_work_order` fails with `publication_rejected`.

### Prerequisite Rule
For any processing tool, if any input from `produces` is missing in `available_outputs`, the operation fails with `missing_processing_prerequisite`.

### Processing Order Rule
If required_output is not present in starting_stock, first action is `inspect` to identify missing prerequisites.

### Submission Tool Rules
- If target is `product_delivery` (required_output is 'delivered'), use `deliver` for submission.
- If target is `local_order` (specific output), use `finish_work_order` for submission.
- If target is 'Produce and deliver one qualified product', use `deliver` for submission.

### Dependency Chain Rules
- `package_unit` requires `assemble_unit`
- `deliver` requires `package_unit`
- `tune_unit` requires `package_unit`

### Rule: form_core requires `activated_joint` and `shape_joint`
- `form_core` cannot be executed if `activated_joint` or `shape_joint` is unavailable

### Rule: shape_joint requires `treated_core`, `assemble_unit`, and `activated_joint`
- `shape_joint` cannot be executed if any of these are missing
