# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core preparation, joint activation, assembly, calibration, tuning, packaging, and final delivery in the required sequence.

## Possible Strategies
1. Execute core preparation steps: `treat_core` → `form_core` (prerequisite chain from dependency-w08-r05)
2. Process joints: `shape_joint` (requires `activate_joint` from starting_stock)
3. Assemble core and joints: `assemble_unit` (dependent on core/joint outputs)
4. Calibrate and tune: `calibrate_bench` → `tune_unit` (critical for acceptance)
5. Package and deliver: `package_unit` → `deliver` (final submission via delivery tool)

## Retrieved Lessons
- **Core Preparation**: Must follow `treat_core` → `form_core` sequence (dependency-w08-r05)
- **Joint Processing**: `shape_joint` requires `activate_joint` from starting_stock (dependency-w08-r18)
- **Assembly Dependency**: `assemble_unit` needs treated core, shaped joint, and activated joint (dependency-w08-r05)
- **Submission Rule**: Final delivery requires `package_unit` output (dependency-w08-r09)

## Execution Checklist
1. **Core Preparation**  
   - Execute `treat_core` (consumes 1 work unit)  
   - Verify `output:treat_core` via `inspect`  
   - Execute `form_core` (consumes 1 work unit)  
   - Verify `output:form_core` via `inspect`  

2. **Joint Processing**  
   - Execute `shape_joint` (consumes 1 work unit)  
   - Verify `output:shape_joint` via `inspect`  
   - (Note: `activate_joint` is already in starting_stock, no action needed)  

3. **Assembly**  
   - Execute `assemble_unit` (consumes 1 work unit)  
   - Verify `output:assemble_unit` via `inspect`  

4. **Calibration & Tuning**  
   - Execute `calibrate_bench` (consumes 1 work unit)  
   - Verify `output:calibrate_bench` via `inspect`  
   - Execute `tune_unit` (consumes 1 work unit)  
   - Verify `output:tune_unit` via `inspect`  

5. **Packaging & Delivery**  
   - Execute `package_unit` (consumes 1 work unit)  
   - Verify `output:package_unit` via `inspect`  
   - Submit via `deliver` (costs 0 work units)  

## Cautions
- **Prerequisite Dependency**: Skipping `treat_core` or `form_core` invalidates the workflow  
- **Resource Limits**: 24 work units available (5 used in core/joint steps, 19 remaining)  
- **Submission Tool**: Use `deliver` only after all packaging steps (not `finish_work_order`)  
- **Single-Use Rule**: Repeating any step scraps the workpiece (e.g., reprocessing `form_core`)  
- **Call Limit**: 32 calls available (9 steps + 1 submission = 10 calls used, 22 remaining)  

Current observations and environment feedback always override this skill.