

**Ordered Processing Constraints**
1. `calibrate_bench` → `form_core` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`
2. `output:activate_joint` → `shape_joint` → `assemble_unit`
3. `treat_core` must precede `form_core` in product delivery workflows
4. `calibrate_bench` must precede `form_core` AND `assemble_unit`
5. `assemble_unit` must precede `tune_unit`
6. `package_unit` must precede `deliver`

**Core Dependency Rules**
- `assemble_unit` requires: `output:form_core` AND `output:shape_joint` (R05/R09)
- `shape_joint` requires input: `output:activate_joint` (R12)
- `form_core` requires input: `output:calibrate_bench` (R11)
- `tune_unit` requires: `assemble_unit` AND `calibrate_bench` outputs (R16)
- `package_unit` requires: `tune_unit` output (R17)
- `deliver` requires: `package_unit` output (R18)

**Product Acceptance Rule**: Submission via `finish_work_order` for product-luma/product-vela requires all of: `output:assemble_unit`, `output:package_unit`, and `output:form_core` to be present in `available_outputs`.

**State Transition Constraints**
- Reordering operations like `treat_core` before `form_core` or `calibrate_bench` after `assemble_unit` causes irreversible failure (R20)
- `form_core` adds `output:form_core` to available_outputs
- `treat_core` adds `output:treat_core`
- `assemble_unit` adds `output:assemble_unit`
- `shape_joint` adds `output:shape_joint`

**Submission Rules**
- Use `deliver` only when all product acceptance rule outputs are present
- Use `finish_work_order` only when required_output is in available_outputs
- Processing steps must be completed in sequence to produce necessary outputs for submission
