# Product-Solis Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-solis by sequentially executing core preparation, joint activation, unit assembly, tuning, and packaging steps using the provided treated core stock.

## Possible Strategies
1. **Direct Core Formation**: Use the pre-existing treated core to produce formed core via `form_core` (no need for `treat_core`).
2. **Joint Preparation**: Shape and activate joints using `shape_joint` and `activate_joint` to prepare for assembly.
3. **Unit Assembly**: Combine the formed core and activated joints in `assemble_unit`.
4. **Final Processing**: Tune the assembled unit with `tune_unit` and package the final product using `package_unit`.
5. **Submission**: Validate all required outputs via `inspect` before submitting via `finish_work_order`.

## Retrieved Lessons
- **Direct Core Formation** (dependency-w03-r02): `form_core` can be applied directly to the pre-existing `treat_core` in starting stock.
- **Sequential Processing** (dependency-w03-r10): `shape_joint` and `activate_joint` must precede `assemble_unit` to meet product-solis acceptance rules.
- **Complete Outputs Before Submission** (dependency-w03-r18): All required outputs (`form_core`, `assemble_unit`, `tune_unit`, `package_unit`) must be completed before using `finish_work_order`.

## Execution Checklist
1. **Confirm Treated Core Availability**  
   - Use `inspect` to verify `treat_core` is present in starting stock.  
   - Execute `form_core` to produce `output:form_core` (cost: 1 work unit).  

2. **Shape and Activate Joints**  
   - Run `shape_joint` to produce `output:shape_joint` (cost: 1 work unit).  
   - Run `activate_joint` to produce `output:activate_joint` (cost: 1 work unit).  

3. **Assemble Unit**  
   - Use `assemble_unit` with `form_core` and `shape_joint`/`activate_joint` outputs (cost: 1 work unit).  

4. **Tune and Package**  
   - Execute `tune_unit` to produce `output:tune_unit` (cost: 1 work unit).  
   - Run `package_unit` to produce `output:package_unit` (cost: 1 work unit).  

5. **Final Submission**  
   - Use `inspect` to confirm all outputs (`form_core`, `assemble_unit`, `tune_unit`, `package_unit`) are available.  
   - Submit via `finish_work_order` (cost: 0 work units).  

## Cautions
- **Prerequisite Checks**: Skip steps if outputs are already present (e.g., `treat_core` eliminates need for `treat_core`).  
- **Resource Limits**: Monitor remaining work units (24 total) and calls (32 total) to avoid exceeding limits.  
- **Order Sensitivity**: Disregard steps that fail due to missing prerequisites (e.g., `form_core` without `treat_core` permanently scraps the workpiece).  
- **Submission Validity**: Only use `finish_work_order` after verifying all required outputs are complete.  

Current observations and environment feedback always override this skill.