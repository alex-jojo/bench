

**Dependency Rules**
- `assemble_unit`: Requires `form_core` and `treat_core` (R13/R18 + success group)
- `finish_work_order` (product-orion): Requires `assemble_unit` and `package_unit` (R18/R19)
- `calibrate_bench`: Requires `shape_joint` (success group overrides R14)
- `package_unit`: Requires `assemble_unit` and `calibrate_bench` (R16/R17)
- `deliver`: Requires `package_unit` (R20)
- `tune_unit`: Requires `calibrate_bench` (R15)
- `form_core`: Requires `shape_joint` (R11)
- `shape_joint`: Requires `treat_core` (R12)

**Ordered Execution Rules**
- `treat_core` → `shape_joint` → `form_core` → `assemble_unit`
- `shape_joint` → `calibrate_bench` → `package_unit`/`tune_unit`
- `package_unit` → `finish_work_order`/`deliver`
- `treat_core` is prerequisite for all downstream steps

**Submission Tool Rules**
- Use `deliver` when target is "delivered" and requires: [output:form_core, output:shape_joint, output:calibrate_bench, output:tune_unit, output:assemble_unit, output:package_unit]
- Use `finish_work_order` for product/local targets (e.g., output:treat_core)
- `deliver` requires all product-stage outputs explicitly

**Output Production Rules**
- `output:form_core` ← `form_core`
- `output:calibrate_bench` ← `calibrate_bench`
- `output:assemble_unit` ← `assemble_unit`
- `output:treat_core` ← `treat_core`
- `output:shape_joint` ← `shape_joint`
- `output:package_unit` ← `package_unit`
- `output:tune_unit` ← `tune_unit`
