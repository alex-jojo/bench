---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Deliverable-specific processing requirements
- If the target deliverable is `output:form_core`, execute `form_core` operation regardless of starting_stock contents.
- If the target deliverable is `output:treat_core`, direct submission via `finish_work_order` is valid without intermediate steps.

### Product acceptance rules
- **product-solis** requires outputs: `activate_joint`, `shape_joint`, `form_core`, `treat_core` (confirmed by W04/R04 submission).
- **product-luma** requires outputs: `assemble_unit`, `form_core`, `treat_core`, `shape_joint`, `activate_joint` (confirmed by W04/R05 sequence).
- **product order** requires sole output: `calibrate_bench` (confirmed by W04/R06 direct success).

### Delivery acceptance requirements
- Requires `assemble_unit` and `package_unit` outputs, plus all pre-existing starting_stock items (`form_core`, `treat_core`, `calibrate_bench`).
- `package_unit` requires `tune_unit` as prerequisite (confirmed by W04/R17 failure).
- `tune_unit` is optional unless required by other steps.

### Mandatory operations
- `shape_joint` requires `activate_joint` as prerequisite (confirmed by W04/R13 failure).
- `assemble_unit` must precede `package_unit` (confirmed by W04/R08/R09 sequences).
- `form_core` and `treat_core` are prerequisites for both product-solis and product-luma (confirmed by W04/R04/R05).

### Terminal acceptance
- Submit via `finish_work_order` for direct deliverables (`treat_core`, `calibrate_bench`).
- Submit via `deliver` for product-solis/luma/delivery with all acceptance rule outputs.

### Resolved conflicts
- `package_unit` requires `tune_unit` (W04/R17), overriding Cluster 0's `tune_unit` optional claim.
- `shape_joint` requires `activate_joint` (W04/R13), overriding Cluster 100's invalid claim.

