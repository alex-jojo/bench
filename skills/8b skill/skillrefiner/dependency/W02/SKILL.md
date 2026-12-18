---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Starting Stock
- `output:treat_core` may be present in starting_stock (W02/R02, W02/R10, W02/R15)
- `output:activate_joint` may be present in starting_stock (W02/R04, W02/R07, W02/R15)
- `output:form_core` may be present in starting_stock (W02/R05, W02/R07, W02/R09)
- `output:calibrate_bench` may be present in starting_stock (W02/R06, W02/R07, W02/R09)

### Successful Operations
1. **Direct tool usage** for targets requiring: 
   - `output:activate_joint` (W02/R03)
   - `output:shape_joint` (W02/R04)
   - `output:calibrate_bench` (W02/R06)
   - *No prerequisites required for these direct outputs*
2. **Mandatory prerequisites**:
   - `form_core` is required for `assemble_unit` (W02/R05, W02/R07, W02/R10)
   - `shape_joint` requires `activate_joint` (W02/R07, W02/R10, W02/R12)
   - `form_core` requires `shape_joint` and `calibrate_bench` (W02/R10, W02/R14, W02/R17)
   - `tune_unit` requires `shape_joint`, `calibrate_bench`, and `form_core` (W02/R07, W02/R16, W02/R18)
3. **Conditional processing**:
   - `treat_core` must be processed if not in starting_stock (W02/R10 vs W02/R07)
   - `package_unit` is required for product delivery acceptance (W02/R17, W02/R20)

### Rejected Operations
- `form_core` failed due to missing `activate_joint` (W02/R11, W02/R12, W02/R13)
- `assemble_unit` failed due to missing `shape_joint` or `tune_unit` (W02/R13, W02/R14, W02/R19)
- `tune_unit` failed due to unmet dependencies (W02/R16, W02/R18)
- `package_unit` failed due to untested dependencies (W02/R17, W02/R20)

### Terminal Acceptance
- **Local targets**: Use `finish_work_order` with required output (W02/R01, W02/R03, W02/R06)
- **Product delivery**: Use `deliver` with `package_unit` output (W02/R17, W02/R20)
- **Product-nova**: Requires `assemble_unit` and `tune_unit` (W02/R07, W02/R10, W02/R19)

### Unresolved Branches
- Whether `treat_core` can be skipped if `form_core` is present (W02/R02 vs W02/R10)
- Whether `package_unit` is optional for certain targets (W02/R09 vs W02/R17)

