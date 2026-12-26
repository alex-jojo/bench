

**Product-Specific Dependencies**
| Product     | Required Operations                                                                 | Prerequisites                                                                 |
|-------------|-------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| product-luma| `assemble_unit` → `finish_work_order`                                               | `form_core`, `shape_joint`, `calibrate_bench`, `activate_joint`              |
| product-nova| `tune_unit` → `finish_work_order`                                                   | `activate_joint`, `shape_joint`, `assemble_unit` (if not in starting_stock) |
| package_unit| `package_unit` → `deliver`                                                          | `assemble_unit`, `tune_unit`                                                |

**Submission Rules**
1. Use `finish_work_order` when:
   - All required outputs for a product are in `available_outputs`
   - For local outputs (e.g., `output:treat_core`), submission is valid immediately
2. Use `deliver` exclusively for delivery orders requiring `output:package_unit`
3. Repeating operations or using incomplete prerequisites scraps the workpiece

**Resource Management**
- Each processing step consumes 1 work unit (e.g., `form_core`, `treat_core`)
- Starting_stock skips pre-existing outputs (e.g., R08)
- Inspections are optional but recommended for complex dependencies

**State Transition Constraints**
- `assemble_unit` execution requires: `calibrate_bench` in available_outputs AND `output:form_core` + `output:shape_joint` completed
- `tune_unit` execution requires: `assemble_unit` in available_outputs
- `package_unit` execution requires: `assemble_unit` AND `tune_unit` in available_outputs
- `deliver` execution requires: `package_unit` in available_outputs
