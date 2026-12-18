

## Submission Tool Selection
- If the target is 'delivered', use the 'deliver' submission tool. If the target is a local output, use the 'finish_work_order' submission tool.

## Inspection Requirement
- For local targets, perform an inspection after processing the required tool to confirm the output is available.

## Processing Dependencies
- `form_core` requires `output:treat_core` (from starting_stock) and produces `output:form_core`
- `shape_joint` requires `output:activate_joint` (from starting_stock) and produces `output:shape_joint`
- `assemble_unit` requires no inputs and produces `output:assemble_unit`
- `calibrate_bench` requires no inputs and produces `output:calibrate_bench`
- `tune_unit` requires no inputs and produces `output:tune_unit`
- `package_unit` requires no inputs and produces `output:package_unit

## Step Sequencing
- For product delivery: `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`
- For local orders: `inspect` → required processing → `inspect` → `finish_work_order`
- For tuning-station output: `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit` → `finish_work_order`

## form_core prerequisite
- **calibrate_bench** must be completed before form_core can be executed.
- **calibrated_bench** output is required as input for form_core.

## shape_joint prerequisite
- **calibrate_bench** must be completed before shape_joint can be executed.
- **calibrated_bench** output is required as input for shape_joint.

## Submission requirements
- `finish_work_order` requires both `output:assemble_unit` and `output:package_unit` to be present.
- Missing either output results in `publication_rejected`.
