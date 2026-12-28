

Processing steps must be ordered to satisfy prerequisites: 'treat_core' must precede 'form_core', which must precede 'activate_joint'.

## Step Dependency Rules
- assemble_unit requires form_core and activate_joint to be present
- shape_joint requires form_core and treat_core to be present
- product-luma requires calibrate_bench, form_core, activate_joint, shape_joint, and treat_core

## Required Output Presence
If the submission tool is called, all required outputs must be present in available_outputs. If not, publication_rejected is returned.

## Prerequisite Ordering
A processing step cannot be executed unless all required inputs from its description are present in available_outputs. Missing prerequisites result in missing_processing_prerequisite error.

### Rule: Delivery Acceptance Compliance
To submit via `deliver`, all outputs in the acceptance rule must be present. 

**Conditions**: 
- `deliver` action is executed
- `package_unit` not in `available_outputs`

**Effect**: 
- Action is rejected with `publication_rejected` error.
