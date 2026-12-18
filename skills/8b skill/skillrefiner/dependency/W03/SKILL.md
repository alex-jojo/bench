---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `output:activate_joint` is always available
- `output:treat_core` may be present in starting_stock
- `output:calibrate_bench` may be present in starting_stock

### Successful Operations
1. **For target `output:treat_core`**: Use `treat_core` directly without `form_core`/`shape_joint` prerequisites
2. **For target `output:form_core`**: Execute `form_core` regardless of `treat_core` presence
3. **For all targets**: `activate_joint` is required as a prerequisite for `shape_joint` (Cluster 102)
4. **For `tune_unit`**: Requires `calibrate_bench` (from starting_stock or via `calibrate_bench` tool) as prerequisite (Cluster 1)
5. **For `assemble_unit`**: Requires `form_core` (Cluster 100) and `shape_joint` (Cluster 3)
6. **For `package_unit`**: Requires `tune_unit` and `assemble_unit` (Cluster 101)

### Rejected Operations
- `shape_joint` without `activate_joint` (Cluster 102)
- `assemble_unit` without `form_core` (Cluster 100)
- `package_unit` without `tune_unit` or `assemble_unit` (Cluster 101)
- `form_core` without `treat_core` (Cluster 101)

### Terminal Acceptance
- **`finish_work_order`**: Accepts `output:activate_joint` directly (W03/R03)
- **`finish_work_order`**: Accepts `output:shape_joint` when required by target (W03/R04)
- **`deliver`**: Requires all outputs in product-luma acceptance rule (W03/R08): `assemble_unit`, `tune_unit`, and `package_unit`

### Conditional Dependencies
- `shape_joint` is required only when explicitly needed by target acceptance rule (Cluster 2)
- `calibrate_bench` is optional unless required by `tune_unit` (Cluster 1)
- `form_core` is optional unless required by `assemble_unit` (Cluster 100)

### Unresolved
- Calibration (`calibrate_bench`) necessity for product-luma remains untested
- `package_unit` dependency on `calibrate_bench` is unconfirmed
