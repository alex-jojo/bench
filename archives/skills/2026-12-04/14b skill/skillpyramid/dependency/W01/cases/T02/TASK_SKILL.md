# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential product assembly for product-luma with interdependent outputs, resource constraints, and strict processing order requirements.

## Possible Strategies
Follow the core preparation → joint processing → assembly → calibration → post-processing sequence, verifying output dependencies at each step while optimizing work unit and call usage.

## Retrieved Lessons
- **sequential-product-assembly-schema**: Confirmed that product-luma requires interdependent outputs in fixed sequence (form_core → treat_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit).
- **dependency-w01-r05**: Product-luma's baseline workflow includes form_core, activate_joint, shape_joint, and assemble_unit, with treat_core as a prerequisite starting_stock element.
- **product-assembly-workflow**: Emphasizes verification of all required outputs before submission and strict adherence to processing order to avoid scrapping the workpiece.

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior outputs are present (via `inspect`) to avoid reusing incomplete operations.
2. **Core Preparation**: 
   - Run `form_core` (requires no inputs, produces `output:form_core`)
   - Run `treat_core` (requires `output:form_core`, produces `output:treat_core`)
3. **Joint Processing**:
   - Run `activate_joint` (requires `output:treat_core`, produces `output:activate_joint`)
   - Run `shape_joint` (requires `output:activate_joint`, produces `output:shape_joint`)
4. **Assembly**:
   - Run `assemble_unit` (requires `output:shape_joint`, produces `output:assemble_unit`)
5. **Calibration**:
   - Run `calibrate_bench` (requires `output:assemble_unit`, produces `output:calibrate_bench`)
6. **Post-Assembly Processing**:
   - Run `tune_unit` (requires `output:calibrate_bench`, produces `output:tune_unit`)
   - Run `package_unit` (requires `output:tune_unit`, produces `output:package_unit`)
7. **Submission**:
   - Use `finish_work_order` after all required outputs are present (`output:form_core`, `output:treat_core`, `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`)

## Cautions
- **Strict Processing Order**: Reordering operations (e.g., skipping `treat_core` or running `calibrate_bench` before `assemble_unit`) will fail acceptance or scrap the workpiece.
- **Resource Constraints**: 24 work units and 32 calls available. Avoid redundant `inspect` actions; infer completed operations from available outputs.
- **Starting Stock Mismatch**: If `output:treat_core` is missing from starting_stock (as in this case), `form_core` must be executed first to generate it. This may increase call/work unit usage compared to pre-treated stock scenarios.
- **Submission Timing**: Submit only after all required outputs are confirmed via `inspect` or inferred from `episode_completed_operations`. Premature submission will fail.

Current observations and environment feedback always override this skill.