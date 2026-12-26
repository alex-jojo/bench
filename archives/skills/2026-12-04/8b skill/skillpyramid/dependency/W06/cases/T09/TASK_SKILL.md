# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core formation, joint shaping, bench calibration, assembly, core treatment, tuning, packaging, and final delivery in sequence.

## Possible Strategies
Execute the following steps in order: activate_joint → shape_joint → form_core → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. This sequence ensures all prerequisites are met for each operation.

## Retrieved Lessons
- **Joint Shaping Reuse**: Use `shape_joint` after `activate_joint` is available (dependency-w06-r08, dependency-w06-r09).
- **Sequential Processing**: Core formation (`form_core`) must precede assembly (`assemble_unit`), and calibration (`calibrate_bench`) must precede tuning (`tune_unit`) (dependency-w06-r09).
- **Resource Management**: Each step consumes 1 work unit, leaving 16 units remaining after 8 steps (task_instruction).

## Execution Checklist
1. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (required for `shape_joint`).  
2. **Shape Joint**: Run `shape_joint` using `output:activate_joint` to produce `output:shape_joint`.  
3. **Form Core**: Run `form_core` to produce `output:form_core`.  
4. **Assemble Unit**: Run `assemble_unit` using `output:shape_joint` and `output:activate_joint` to produce `output:assemble_unit`.  
5. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.  
6. **Tune Unit**: Run `tune_unit` using `output:assemble_unit` and `output:calibrate_bench` to produce `output:tune_unit`.  
7. **Package Unit**: Run `package_unit` using all prior outputs to produce `output:package_unit`.  
8. **Deliver**: Run `deliver` to submit the final product (requires all outputs: `assemble_unit`, `calibrate_bench`, `package_unit`, and starting stock items `form_core`, `treat_core`, `activate_joint`).  

## Cautions
- Ensure `output:activate_joint` is available before `shape_joint`.  
- Do not skip `calibrate_bench` as it is required for `tune_unit`.  
- Verify all outputs are in `available_outputs` before final delivery.  
- Avoid redundant operations; repeating a completed step scraps the workpiece.  
- Use `inspect` if intermediate steps fail to confirm prerequisites.  

Current observations and environment feedback always override this skill.