

### Rule: form_core requires activated_joint and shape_joint
- If `available_outputs` contains `output:activate_joint` and `output:shape_joint`, then `form_core` can be executed. Otherwise, it is invalid.
- Precedence: 1
- Label: valid_form_core
- Default: invalid

### Rule: calibrate_bench requires formed_core and treat_core
If calibrate_bench is attempted, then formed_core and treat_core must be processed. Otherwise, the operation is invalid.

### Rule: tune_unit requires formed_core and treat_core
If tune_unit is attempted, then formed_core and treat_core must be processed. Otherwise, the operation is invalid.

### Rule: package_unit requires formed_core and treat_core
If package_unit is attempted, then formed_core and treat_core must be processed. Otherwise, the operation is invalid.

### Rule: no reprocessing of completed operations
If an operation is already completed (e.g., treat_core), attempting it again is invalid and voids the work order.

## Prerequisite Rules
- `assemble_unit` requires `form_core` and `treat_core` to be completed.
- `treat_core` requires `activate_joint` to be present.
- `form_core` requires `activate_joint` to be present.
- `shape_joint` requires `activate_joint` to be present.
- Attempting processing without required prerequisites results in `missing_processing_prerequisite` failure.

required_output_sequence: [form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit] → deliver
