

**Workflow Constraints**
1. **Order Constraints**: form_core requires treat_core; shape_joint requires activate_joint; tune_unit ↔ package_unit (mutual dependency).
2. **Delivery Steps**: form_core, assemble_unit, calibrate_bench, tune_unit, package_unit (order-independent but all required for deliver).
3. **Optimization**: Reuse starting_stock outputs; prioritize steps with no prerequisites; confirm outputs via inspect before submission.

**Submission Validation Rules**
| Submission Tool | Requirements | Evidence |
|---|---|---|
| finish_work_order | Target output must exist in available_outputs (confirmed via inspect) | R05, R01 |
| deliver | All delivery steps (form_core, assemble_unit, calibrate_bench, tune_unit, package_unit) must be complete | R10/R08 |
| All submissions | Mandatory inspect before submission | All trajectories |

**Product Acceptance Requirements**
| Product | Required Outputs |
|---|---|
| product-luma | form_core, treat_core, assemble_unit |
| product-vela | form_core, treat_core, assemble_unit, shape_joint, package_unit |

**Tool Prerequisites**
| Tool | Required Inputs |
|---|---|
| calibrate_bench | activate_joint, shape_joint |
| assemble_unit | form_core, treat_core |
