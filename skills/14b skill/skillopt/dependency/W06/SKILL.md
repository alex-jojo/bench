

**Dependencies**
- `form_core` requires input: `output:activate_joint` (must be available in starting_stock or generated via `activate_joint` before execution)
- `shape_joint` requires input: `output:activate_joint` (must be available in starting_stock or generated via `activate_joint` before execution)
- `assemble_unit` requires `output:treat_core`, `output:form_core`, and `output:shape_joint` to be present in available_outputs before execution.
- `tune_unit` requires `assemble_unit` and `package_unit` outputs to be present in available_outputs before execution.
- `calibrate_bench` requires `assemble_unit` output to be present in available_outputs before execution.
- `package_unit` requires `assemble_unit`, `calibrate_bench`, and `tune_unit` to produce `output:package_unit`.
- `deliver` requires all outputs: `output:activate_joint`, `output:form_core`, `output:treat_core`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit` (observed in R10/R08 success)
- `deliver` also requires: `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit` (observed in R09 success)
- `product-vela` requires `output:package_unit` and `output:calibrate_bench` to be completed for acceptance.
- `finish_work_order` requires only the specific target output (e.g., `output:shape_joint` in R04, `output:activate_joint` in R03)

**Processing Rules**
- Each processing step (e.g., `form_core`, `treat_core`) consumes 1 work unit and 1 call.
- Repeating a completed step scrapps the workpiece and ends the order.
- `treat_core` has no input dependencies and directly produces `output:treat_core`.
- `starting_stock` determines pre-existing outputs (e.g., skipping steps if outputs are already present).

**Submission Rules**
- `finish_work_order` can be used when the target `required_output` is in available_outputs, regardless of other outputs.
- `deliver` requires all outputs specified in its acceptance rules (two distinct conditions observed in success trajectories).

**Inspection Usage**
- Use `inspect` to verify available_outputs and episode_completed_operations when starting_stock is uncertain or prerequisites are unclear. It does not consume work units or calls.
