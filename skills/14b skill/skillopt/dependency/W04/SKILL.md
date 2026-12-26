

## Processing Dependencies
- **form_core**: No inputs, produces `output:form_core` (used in R02/R05)
- **calibrate_bench**: No inputs, produces `output:calibrate_bench` (used in R06)
- **tune_unit**: No inputs, produces `output:tune_unit` (used in R07)
- **activate_joint**: No inputs, produces `output:activate_joint` (required for shape_joint)
- **shape_joint**: Requires `output:activate_joint`, produces `output:shape_joint` (required for assemble_unit)
- **assemble_unit**: Requires `output:shape_joint`, `output:treat_core`, `output:form_core`, `output:activate_joint`, produces `output:assemble_unit` (used in R09/R05)
- **package_unit**: Requires `output:assemble_unit`, produces `output:package_unit` (used in R09)
- **treat_core**: No inputs, produces `output:treat_core` (required for assemble_unit)

## Order of Operations
- **Delivery (R09)**: Fixed sequence required:
  `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver` (7 steps)
- **Local outputs (R02/R06/R07)**: Flexible order as long as target output is produced before submission
- **Product-luma (R05)**: Requires sequence `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` (5 steps)

## State Transition Rules
1. Processing operations add exactly one output to `available_outputs` (e.g., `treat_core` → [output:treat_core])
2. Inspection reports `available_outputs` and `episode_completed_operations`
3. Work units decrease by 1 per processing operation
4. Repeating completed operations scrapps the workpiece and ends the order

**State Transition Constraints**
- `shape_joint` → must have [output:activate_joint] in available_outputs
- `assemble_unit` → must have [output:shape_joint], [output:treat_core], [output:form_core], [output:activate_joint] in available_outputs
- `package_unit` → must have [output:assemble_unit] in available_outputs
- `deliver` → must have all R09 outputs in available_outputs
