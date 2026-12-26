

**Core Dependencies**
- `form_core` requires `output:treat_core` (support: 2)
- `shape_joint` requires `output:activate_joint` (support: 2)
- `treat_core` can be produced directly from starting_stock (support: 6)

**Assembly Processing Chain**
- `assemble_unit` requires sequential processing: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` (support: 6)
- `calibrate_bench` requires `assemble_unit` (support: 4)
- `tune_unit` requires `assemble_unit` (support: 4)

**Delivery & Submission Requirements**
- `deliver` requires 6 outputs: `output:form_core`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`, and `output:shape_joint` (support: 6)
- `finish_work_order` requires only the named output (e.g., `output:shape_joint`) (support: 6)

**Resource & Operation Constraints**
- Every processing operation consumes 1 work unit (support: 4)
- Missing prerequisites result in `candidate_void` and permanent scrapping (support: 4)
- Inspection costs 0 work units and confirms available_outputs (support: 6)
