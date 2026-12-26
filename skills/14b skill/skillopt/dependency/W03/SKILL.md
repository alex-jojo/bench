

**Processing Operation Dependencies**
- `shape_joint` requires `activate_joint` to be completed before execution.
- `form_core` requires `output:treat_core` to be present in available_outputs.
- `assemble_unit` requires `output:form_core`, `output:activate_joint`, and `output:shape_joint` to be present in available_outputs.
- `tune_unit` requires `output:calibrate_bench` to be present in available_outputs.
- `package_unit` requires `assemble_unit` to be successfully completed and listed in available_outputs.
- `deliver` requires `package_unit` to be present in available_outputs.

**Product Acceptance Dependency Rules**
- `product-solis` requires `output:assemble_unit` AND `output:package_unit`
- `product-luma` requires `output:form_core` AND `output:package_unit`

**State Transition Constraints**:
- Action: `package_unit` requires `assemble_unit` completion (output:assemble_unit) to produce output:package_unit
- Action: `deliver` is rejected with publication_rejected if `package_unit` is not in available_outputs

**Critical System Rules**
- Processing steps with missing prerequisites or repeated operations permanently scrap the workpiece and end the order.
- All product acceptance rules must be satisfied before submission (including deliver and finish_work_order operations).

### Processing Order Rules
- For **product targets** (e.g., `product-luma`): Process steps in this order, skipping if already present:
  `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`
- For **delivery targets**: Additional steps like `tune_unit` and `package_unit` are required after core steps.
