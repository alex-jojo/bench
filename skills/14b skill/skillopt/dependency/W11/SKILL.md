

**Operational Sequences**
1. Check starting_stock for required outputs
2. Execute missing operations in prerequisite order:
   - `form_core` → `treat_core` (for assemble_unit)
   - `shape_joint` → `calibrate_bench` → `tune_unit` (for product-orion)
3. Use `inspect` to validate progress
4. Submit via `finish_work_order` if required_output is present, else use `deliver` when all 7 delivery outputs are available

**Delivery Requirements**
- `deliver` requires: `output:form_core`, `output:treat_core`, `output:shape_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:package_unit`, `output:tune_unit`
- `finish_work_order` only needs the specific `required_output` field value present in available_outputs

**Core Processing Dependencies**
- `tune_unit` requires `output:calibrate_bench` to be present in available_outputs before execution.
- `package_unit` requires both `output:assemble_unit` and `output:tune_unit` to be present in available_outputs before execution.

**State Transition Rules**
- When executing `tune_unit`, verify `output:calibrate_bench` exists. Absence triggers irreversible scrapping.
- When executing `package_unit`, verify both `output:assemble_unit` and `output:tune_unit` exist. Absence triggers irreversible scrapping.
