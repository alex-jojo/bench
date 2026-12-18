---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `output:activate_joint` is available in starting_stock for direct use in `shape_joint` (W05/R04)
- `output:treat_core` is available in starting_stock for `form_core` (W05/R02)
- `output:form_core` and `output:treat_core` may coexist in starting_stock (W05/R06)

### Successful Operations
1. **Local targets**:
   - `treat_core` succeeds alone (W05/R01)
   - `form_core` requires `output:treat_core` or `calibrate_bench` (W05/R11, W05/R12)
   - `shape_joint` requires `output:activate_joint` (W05/R12, W05/R10)
   - `assemble_unit` requires `form_core`, `shape_joint`, and `treat_core` (W05/R05, W05/R09)
   - `tune_unit` succeeds standalone (W05/R07)

2. **Product delivery**:
   - Requires sequential execution: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver` (W05/R08, W05/R10)
   - `package_unit` is mandatory for delivery (W05/R20)

### Rejected Operations
- `form_core` fails without `calibrate_bench` or `treat_core` (W05/R11)
- `assemble_unit` fails without `form_core` (W05/R13)
- `tune_unit` fails without `assemble_unit` (W05/R17)
- `package_unit` fails without `tune_unit` (W05/R18)
- `deliver` fails without `package_unit` (W05/R20)

### Terminal Acceptance
- **Local targets**:
  - `treat_core` accepts `output:treat_core` (W05/R01)
  - `form_core` accepts `output:form_core` (W05/R02)
  - `shape_joint` accepts `output:shape_joint` (W05/R04)
  - `tune_unit` accepts `output:tune_unit` (W05/R07)
- **Product delivery**:
  - Accepts `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit` (W05/R08, W05/R10)

### Prerequisites
- `form_core` requires `output:treat_core` or `calibrate_bench` (W05/R11)
- `shape_joint` requires `output:activate_joint` (W05/R12)
- `assemble_unit` requires `form_core`, `shape_joint`, and `treat_core` (W05/R05)
- `calibrate_bench` requires unmet inputs beyond `activate_joint`, `shape_joint`, and `treat_core` (W05/R15)
- `package_unit` requires `tune_unit` (W05/R18)

### Conflicts
- `assemble_unit` does **not** require `treat_core` (W05/R13) but requires `form_core` (W05/R05)
- `calibrate_bench` is optional in some paths (W05/R06) but mandatory in product delivery (W05/R08)

