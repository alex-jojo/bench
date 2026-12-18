---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `output:treat_core` is available by default
- `output:activate_joint` is available by default

### Processing Requirements

#### Local Order (finish_work_order)
- Requires: `output:form_core`, `output:shape_joint`, `output:assemble_unit`
- Optional: `output:calibrate_bench`
- Use `finish_work_order` when all required outputs are available

#### Product Delivery (deliver)
- Requires: `output:treat_core`, `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`
- Mandatory: `output:package_unit`
- Use `deliver` for delivery acceptance

### Tool Prerequisites

| Tool | Required Inputs | Output | Notes |
|------|----------------|--------|------|
| `treat_core` | None | `output:treat_core` | Always available in starting stock |
| `form_core` | `output:treat_core` | `output:form_core` | Must precede `assemble_unit` |
| `shape_joint` | `output:activate_joint` | `output:shape_joint` | Must precede `assemble_unit` |
| `calibrate_bench` | None | `output:calibrate_bench` | Optional for most targets, required for product-vela |
| `assemble_unit` | `output:form_core`, `output:shape_joint` | `output:assemble_unit` | Must follow core preparation and joint shaping |
| `tune_unit` | `output:calibrate_bench` | `output:tune_unit` | Requires calibration before tuning |
| `package_unit` | All prior outputs | `output:package_unit` | Mandatory for delivery |

### Acceptance Rules
- **Local order**: Submit via `finish_work_order` when `form_core`, `shape_joint`, and `assemble_unit` are complete
- **Product delivery**: Submit via `deliver` when all six core steps (treat_core, form_core, shape_joint, assemble_unit, tune_unit, package_unit) are complete
- **Product-vela**: Submit via `deliver` when `shape_joint` and `calibrate_bench` are complete (optional steps may vary)

### Terminal States
- **Success**: All required outputs are available and submission tool succeeds
- **Failure**: Missing prerequisites (e.g., `form_core` without `treat_core`, `tune_unit` without `calibrate_bench`)
- **Rejected**: Submission tool used incorrectly (e.g., `finish_work_order` for delivery)

### Resolved Conflicts
- `form_core` requires `treat_core` (W06/R02, W06/R11)
- `shape_joint` requires `activate_joint` (W06/R04, W06/R12)
- `tune_unit` requires `calibrate_bench` (W06/R16, W06/R17)
- `package_unit` is mandatory for delivery (W06/R18, W06/R20)
- `deliver` is required for product-vela (W06/R06, W06/R19)

