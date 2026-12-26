

## Core Dependency Rules

- **form_core** requires `output:treat_core` as a prerequisite input
- **shape_joint** requires `output:activate_joint` as a prerequisite input
- **assemble_unit** requires: `calibrate_bench`, `shape_joint`, `output:activate_joint`, `output:treat_core`, `output:form_core`
- **package_unit** requires `tune_unit` (must be present in available_outputs)
- **tune_unit** requires `package_unit` (must be present in available_outputs)

These dependencies must be satisfied before attempting the corresponding operations. Failure to meet prerequisites results in permanent workpiece scrapping.

**Resource Rules**
- Each processing operation (e.g., treat_core, form_core) consumes exactly 1 work unit and 1 call.
- Repeating a completed operation permanently scrapps the workpiece and ends the order.
- Inspect confirms available_outputs without consuming resources.

**Stock Dependency Rule**
- If starting_stock contains an output (e.g., "activated joint output is already present"), the corresponding processing step (e.g., activate_joint) is not required.

**Delivery Workflow Rules**
- Required outputs: [output:treat_core, output:form_core, output:shape_joint, output:calibrate_bench, output:assemble_unit, output:tune_unit, output:package_unit]
- Submission tool: `deliver`
- All processing steps must be completed in any order, but no repeats allowed.
- **Local Output Rules**: Required output: [specific output name from task]; Submission tool: `finish_work_order`; Only the processing step that produces the target output is needed.
