# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core formation, joint shaping, unit assembly, tuning, packaging, and delivery operations using the pre-existing treated core.

## Possible Strategies
1. Confirm the treated core is available from starting stock.
2. Form the core using the treated core input.
3. Shape the joint for assembly.
4. Activate the joint to prepare it for assembly.
5. Assemble the unit using the formed core and shaped joint.
6. Calibrate the bench to ensure fixture readiness.
7. Tune the assembled unit for final adjustments.
8. Package the completed product.
9. Submit the product for delivery acceptance.

## Retrieved Lessons
- **Dependency-w01-r02**: Directly use `form_core` on the pre-existing `treat_core` to produce `form_core` output.
- **Dependency-w01-r08**: Execute `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` in sequence after core formation.
- **Dependency-w01-r07**: Ensure `shape_joint` precedes `activate_joint`, which is required for `assemble_unit`.

## Execution Checklist
1. **Inspect** available outputs to confirm `treat_core` is present (starting stock).  
2. **Form core** using `form_core` (input: `treat_core` → output: `form_core`).  
3. **Shape joint** using `shape_joint` (input: `form_core` → output: `shape_joint`).  
4. **Activate joint** using `activate_joint` (input: `shape_joint` → output: `activate_joint`).  
5. **Assemble unit** using `assemble_unit` (inputs: `form_core`, `activate_joint` → output: `assemble_unit`).  
6. **Calibrate bench** using `calibrate_bench` (output: `calibrate_bench`).  
7. **Tune unit** using `tune_unit` (input: `assemble_unit` → output: `tune_unit`).  
8. **Package unit** using `package_unit` (input: `tune_unit` → output: `package_unit`).  
9. **Deliver** the product using `deliver` (requires all intermediate outputs).  

## Cautions
- **Resource Limits**: Monitor work units (24 available) and remaining calls (32). Each step consumes 1 work unit.  
- **Prerequisite Checks**: Ensure all inputs for each tool are available before execution. Missing prerequisites (e.g., unprocessed joints) will fail the task.  
- **Single-Use Constraint**: Repeating any completed operation (e.g., `form_core`) will scrap the workpiece.  
- **Submission Tool**: Use `deliver` only after all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are available.  

Current observations and environment feedback always override this skill.