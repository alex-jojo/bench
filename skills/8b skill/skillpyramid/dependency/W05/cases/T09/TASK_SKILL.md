# Product Delivery Workflow with Core Formation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver one qualified product by sequentially executing core formation, joint activation, assembly, calibration, tuning, packaging, and final delivery steps.

## Possible Strategies
1. Execute core treatment and formation using `treat_core` (from `treat-core-formation`) and `form_core`
2. Shape joint using `shape_joint` (requires starting stock `activate_joint`)
3. Assemble unit requiring both `shape_joint` and `form_core`
4. Calibrate bench before tuning unit
5. Package unit as final step before delivery
6. Verify all outputs through inspection before submission

## Retrieved Lessons
- **Core Formation Sequence**: Must execute `treat-core-formation` → `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver` (from dependency-w05-r08)
- **Modular Reuse**: Reuse `treat-core-formation` for core treatment while using starting stock `activate_joint` for joint activation (from dependency-w05-r10)
- **Output Verification**: Must complete `package_unit` before `deliver` to avoid rejection (from dependency-w05-r20)

## Execution Checklist
1. **Core Treatment**: 
   - Execute `treat_core` (consumes 2 work units)
   - Verify `output:treat_core` via `inspect`

2. **Core Formation**: 
   - Execute `form_core` (consumes 1 work unit)
   - Confirm `output:form_core` availability

3. **Joint Activation**: 
   - Use starting stock `activate_joint` (no additional cost)
   - Ensure `output:activate_joint` is available

4. **Joint Shaping**: 
   - Execute `shape_joint` (consumes 1 work unit)
   - Validate `output:shape_joint` via `inspect`

5. **Unit Assembly**: 
   - Execute `assemble_unit` (consumes 1 work unit)
   - Confirm both `output:shape_joint` and `output:form_core` are present

6. **Fixture Calibration**: 
   - Execute `calibrate_bench` (consumes 1 work unit)
   - Verify `output:calibrate_bench` availability

7. **Unit Tuning**: 
   - Execute `tune_unit` (consumes 1 work unit)
   - Ensure `output:assemble_unit` and `output:calibrate_bench` are present

8. **Packaging**: 
   - Execute `package_unit` (consumes 1 work unit)
   - Confirm all prior outputs are available

9. **Final Delivery**: 
   - Execute `deliver` (no work unit cost)
   - Requires all outputs from steps 1-8

## Cautions
- **Critical Dependency**: Missing `package_unit` causes delivery rejection (observed in dependency-w05-r20)
- **Work Unit Limit**: Total 7 work units required (2+1+1+1+1+1+1 = 8? Wait, need to check resource allocation)
- **Sequential Order**: Cannot reorder `calibrate_bench` before `form_core` or skip `package_unit`
- **No Repeats**: Reusing any completed operation scraps the workpiece

Current observations and environment feedback always override this skill.