# Product Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-nova by sequentially executing core preparation, joint processing, unit assembly, calibration, tuning, packaging, and final submission.

## Possible Strategies
1. Execute core-forming (`form_core`) to create the required formed core (prerequisite for assembly)
2. Shape the preexisting activated joint (`shape_joint`) to produce shaped joint output
3. Assemble unit using formed core and shaped joint
4. Calibrate bench to produce calibrated fixture output
5. Tune assembled unit to produce tuning-station output
6. Package final product for delivery
7. Submit completed product-nova using the designated submission tool

## Retrieved Lessons
- **Core Preparation**: `form_core` must precede `assemble_unit` (dependency-w08-r09)
- **Joint Processing**: `shape_joint` is required for activated joint (dependency-w08-r18)
- **Submission Requirements**: `finish_work_order` requires all outputs in product-nova acceptance rule (dependency-w08-r09)
- **Resource Management**: Each step consumes 1 work unit (dependency-w08-r05)

## Execution Checklist
1. **Verify Treated Core Availability**  
   - Confirm `output:treat_core` is present in starting_stock via `inspect`

2. **Form Core**  
   - Execute `form_core` (consumes 1 work unit)  
   - Verify `output:form_core` availability via `inspect`

3. **Shape Joint**  
   - Execute `shape_joint` (consumes 1 work unit)  
   - Verify `output:shape_joint` availability via `inspect`

4. **Assemble Unit**  
   - Execute `assemble_unit` (consumes 1 work unit)  
   - Verify `output:assemble_unit` availability via `inspect`

5. **Calibrate Bench**  
   - Execute `calibrate_bench` (consumes 1 work unit)  
   - Verify `output:calibrate_bench` availability via `inspect`

6. **Tune Unit**  
   - Execute `tune_unit` (consumes 1 work unit)  
   - Verify `output:tune_unit` availability via `inspect`

7. **Package Unit**  
   - Execute `package_unit` (consumes 1 work unit)  
   - Verify `output:package_unit` availability via `inspect`

8. **Final Submission**  
   - Execute `finish_work_order` (no work unit cost)  
   - Confirm product-nova acceptance via inspection feedback

## Cautions
- **Prerequisite Dependency**: Skipping `form_core` will fail `assemble_unit` (dependency-w08-r09)
- **Resource Limitation**: 6 work units will be consumed (24 available, 18 remaining)
- **Submission Tool**: Use `finish_work_order` instead of `deliver` as specified in task context
- **Order Sensitivity**: Steps must follow sequence; reordering may invalidate workflow
- **Single-Use Constraint**: Repeating any operation will scrap the workpiece

Current observations and environment feedback always override this skill.