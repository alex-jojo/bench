# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by sequentially executing core preparation, joint shaping, assembly, calibration, tuning, and packaging steps, leveraging the pre-supplied activated joint and available resources.

## Possible Strategies
1. **Core Preparation**: Execute `form_core` and `treat_core` to generate required core outputs.  
2. **Joint Shaping**: Use the pre-supplied `activate_joint` to shape the joint via `shape_joint`.  
3. **Assembly**: Combine processed cores and joints using `assemble_unit`.  
4. **Calibration**: Calibrate the bench via `calibrate_bench` to ensure compliance.  
5. **Tuning**: Tune the unit using `tune_unit`.  
6. **Packaging**: Package the completed unit via `package_unit`.  
7. **Delivery**: Submit the product for acceptance via `deliver`.  

## Retrieved Lessons
- **assembly-driven-manufacturing**: Mandatory sequence of core → joint → assembly → calibration → packaging.  
- **dependency-w07-r08**: Pre-supplied `activate_joint` is reused; `form_core` is executed despite pre-existing `treat_core`.  
- **dependency-w07-r17**: Packaging requires `assemble_unit` and `tune_unit`; ensure these are completed before packaging.  

## Execution Checklist
1. **Form Core**: Run `form_core` (requires no inputs, as it is a standalone process).  
2. **Treat Core**: Run `treat_core` (requires `form_core` output).  
3. **Shape Joint**: Run `shape_joint` (requires `activate_joint` from starting stock).  
4. **Assemble Unit**: Run `assemble_unit` (requires `form_core`, `treat_core`, and `shape_joint`).  
5. **Calibrate Bench**: Run `calibrate_bench` (requires `assemble_unit` output).  
6. **Tune Unit**: Run `tune_unit` (requires `assemble_unit` and `calibrate_bench` outputs).  
7. **Package Unit**: Run `package_unit` (requires `assemble_unit`, `tune_unit`, and `calibrate_bench`).  
8. **Deliver**: Run `deliver` (requires all outputs from steps 1–7).  

## Cautions
- **Work Unit Efficiency**: Each processing step consumes 1 work unit; plan steps to avoid exceeding the 24-unit limit.  
- **Prerequisite Checks**: Verify all inputs are available before executing a step (e.g., `package_unit` requires `assemble_unit` and `tune_unit`).  
- **Inspection**: Use `inspect` to confirm intermediate outputs are valid if unsure about qualification.  
- **Single-Use Tools**: Do not reuse completed processing tools (e.g., `form_core` cannot be rerun after completion).  
- **Packaging Failure**: If `package_unit` fails, investigate unobserved inputs (e.g., calibration status) before retrying.  

Current observations and environment feedback always override this skill.